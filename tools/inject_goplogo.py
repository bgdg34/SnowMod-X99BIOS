#!/usr/bin/env python3
"""
Build SnowModGopLogoDxe.efi from common/src/SnowModGopLogoDxe.c and inject it
into one or more SnowMod-X99BIOS board ROM / 8M pairs (e.g. V3R + V3R_DEF).

Behavior per target (zero changes to AMITSE / GraphicsConsole / ConSplitter / FIT):
  1. Replace legacy 7BB28B99 (Logo.bmp) in-place with an exact-size FFS_PAD (0xF0),
     or update existing 5A90D302 if already injected.
  2. Append SnowModGopLogoDxe FFS (0x13 DEPEX=TRUE + 0x02 LZMA(0x10 PE32 + 0x15 UI))
     at the 8-byte-aligned used end of FV[1] (Main DXE FV).
  3. Normalize FV pads/alignment & FV checksums, then run full FIT / module /
     $SPF / NVRAM / audit-ffs checks before writing to disk.

Usage:
    python tools/inject_goplogo.py --board Huananzhi-X99-TF-V3.0-ReBAR-Native
"""

from __future__ import annotations

import argparse
import hashlib
import pathlib
import struct
import subprocess
import sys
import tempfile
import uuid

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
COMMON_SRC = ROOT / "common" / "src"

sys.path.insert(0, str(TOOLS_DIR))
import audit_convergence as ac
import audit_dxe_driver as ad
import converge_roms as cr

GUID_LOGO_BMP = uuid.UUID("7BB28B99-61BB-11D5-9A5D-0090273FC14D").bytes_le
GUID_GOPLOGO_LE = uuid.UUID(ac.GUID_GOPLOGO).bytes_le


def compile_goplogo_efi(build_dir: pathlib.Path) -> bytes:
    build_dir.mkdir(parents=True, exist_ok=True)
    ml64 = cr.find_msvc_tool("ml64.exe")
    cl = cr.find_msvc_tool("cl.exe")
    link = cr.find_msvc_tool("link.exe")

    chk_obj = build_dir / "chkstk.obj"
    obj = build_dir / "SnowModGopLogoDxe.obj"
    efi = build_dir / "SnowModGopLogoDxe.efi"

    cmds = [
        [ml64, "/nologo", "/c", f"/Fo{chk_obj}", str(COMMON_SRC / "chkstk.asm")],
        [cl, "/nologo", "/c", "/O1", "/Oi-", "/Gs999999", "/kernel", "/Zl", "/GS-",
         "/D_AMD64_", f"/Fo{obj}", str(COMMON_SRC / "SnowModGopLogoDxe.c")],
        [link, "/nologo", "/SUBSYSTEM:EFI_BOOT_SERVICE_DRIVER,5.0", "/ENTRY:EfiDriverEntry",
         "/NODEFAULTLIB", "/OPT:REF", "/OPT:ICF", "/BASE:0x10000", "/FIXED:NO", "/RELEASE",
         str(obj), str(chk_obj), f"/OUT:{efi}"],
    ]
    for cmd in cmds:
        p = subprocess.run(cmd, cwd=build_dir, capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError(f"Command failed {' '.join(cmd)}:\n{p.stdout}\n{p.stderr}")

    pe_bytes = cr.recompute_pe_checksum(efi.read_bytes())
    pe_aud = ad.audit_pe_bytes(pe_bytes)
    if not pe_aud["passed"]:
        raise AssertionError(f"PE audit failed for SnowModGopLogoDxe: {pe_aud['issues']}")
    return pe_bytes


def build_goplogo_ffs(pe_bytes: bytes) -> bytes:
    depex = b"\x06\x08"  # EFI_DEP_TRUE, EFI_DEP_END
    ui = "SnowModGopLogoDxe\x00".encode("utf-16le")
    inner_stream = cr.build_sections([(0x10, pe_bytes), (0x15, ui)])
    comp_pl = cr.lzma_compress_efi_with_hdr(inner_stream)
    lzma_sec_data = ac.GUID_LZMA + struct.pack("<HH", 0x18, 0x0001) + comp_pl
    body = cr.build_sections([(0x13, depex), (0x02, lzma_sec_data)])
    return cr.build_ffs(GUID_GOPLOGO_LE, 0x07, 0x00, body, state=0xF8)


def find_fv_used_end(fv_sub: bytes, fv_hl: int) -> int:
    last_end = fv_hl
    for fpos, _fg, _ft, _fb in ac.iter_ffs(fv_sub, fv_hl):
        sz_hdr = struct.unpack_from("<I", fv_sub, fpos + 20)[0] & 0xFFFFFF
        end = (fpos + sz_hdr + 7) & ~7
        if end > last_end:
            last_end = end
    return last_end


def inject_into_8m(orig_8m: bytes, bak8: bytes, new_ffs: bytes, pe_bytes: bytes, is_def: bool) -> bytes:
    buf = bytearray(orig_8m)
    fvs = ac.parse_fvs(bytes(buf))
    if len(fvs) < 2:
        raise RuntimeError(f"Unexpected FV count: {len(fvs)}")

    # 1. Remove 7BB28B99 in-place with exact-size FFS_PAD if present
    main_fv = None
    already_present = False
    for fv_s, fv_l, fv_hl, _ in fvs:
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        for fpos, fg, _ft, _fb in ac.iter_ffs(fv_sub, fv_hl):
            if fg == GUID_LOGO_BMP:
                sz = struct.unpack_from("<I", fv_sub, fpos + 20)[0] & 0xFFFFFF
                pad_ffs = cr.build_ffs_pad(sz)
                assert len(pad_ffs) == sz
                buf[fv_s + fpos : fv_s + fpos + sz] = pad_ffs
                main_fv = (fv_s, fv_l, fv_hl)
            elif fg == GUID_GOPLOGO_LE:
                already_present = True
                main_fv = (fv_s, fv_l, fv_hl)

    if already_present:
        cr.replace_or_relocate_ffs(buf, GUID_GOPLOGO_LE, new_ffs)
    else:
        if main_fv is None:
            # Fallback to FV[1]
            main_fv = (fvs[1][0], fvs[1][1], fvs[1][2])
        fv_s, fv_l, fv_hl = main_fv
        fv_sub = bytes(buf[fv_s : fv_s + fv_l])
        used_end = find_fv_used_end(fv_sub, fv_hl)
        if fv_l - used_end < len(new_ffs) + 64:
            raise RuntimeError(f"Insufficient free space in FV@0x{fv_s:X}: {fv_l - used_end} < {len(new_ffs)}")
        if not all(b == 0xFF for b in buf[fv_s + used_end : fv_s + used_end + len(new_ffs)]):
            raise RuntimeError(f"Target tail @0x{fv_s + used_end:X} is not 0xFF")
        buf[fv_s + used_end : fv_s + used_end + len(new_ffs)] = new_ffs

    cr.normalize_fvs_pads_and_alignment(buf)
    post_8m = bytes(buf)
    assert len(post_8m) == 0x800000

    # Full validation before returning
    fit_ok, fit_msg = ac.check_fit_and_ucode(post_8m)
    if not fit_ok:
        raise AssertionError(f"FIT check failed: {fit_msg}")
    mods, errs = ac.extract_modules(post_8m)
    baks, _ = ac.extract_modules(bak8)
    errs.extend(ac.check_spf_integrity(bak8, post_8m, baks, mods))
    if errs:
        raise AssertionError(f"Module/SPF errors: {errs}")
    nv_chk = ac.audit_nvram(bak8, post_8m, is_def=is_def)
    if nv_chk["issues"]:
        raise AssertionError(f"NVRAM issues: {nv_chk['issues']}")
    if ac.GUID_GOPLOGO not in mods or mods[ac.GUID_GOPLOGO]["pe"] != pe_bytes:
        raise AssertionError("SnowModGopLogoDxe missing or PE mismatch after injection")
    if "7BB28B99-61BB-11D5-9A5D-0090273FC14D" in mods:
        raise AssertionError("Legacy 7BB28B99 Logo.bmp still present")

    return post_8m


def process_board(bdir: pathlib.Path, new_ffs: bytes, pe_bytes: bytes) -> None:
    baks = sorted((bdir / "bak").glob("*.bin")) + sorted((bdir / "bak").glob("*.rom"))
    if not baks:
        raise FileNotFoundError(f"No stock backup in {bdir / 'bak'}")
    bak_raw = baks[0].read_bytes()
    bak8 = bak_raw[0x800000:] if len(bak_raw) == 0x1000000 else bak_raw

    pairs: list[tuple[pathlib.Path, pathlib.Path | None, bool]] = []
    for p8 in sorted(bdir.glob("*_8M.bin")):
        if p8.name.upper().startswith("BACKUP_"):
            continue
        is_def = "_DEF" in p8.name.upper()
        rom_cand = bdir / p8.name.replace("_8M.bin", ".ROM")
        pairs.append((p8, rom_cand if rom_cand.exists() else None, is_def))

    if not pairs:
        raise FileNotFoundError(f"No *_8M.bin pairs found in {bdir}")

    for p8, p_rom, is_def in pairs:
        orig_8m = p8.read_bytes()
        post_8m = inject_into_8m(orig_8m, bak8, new_ffs, pe_bytes, is_def=is_def)
        if p_rom is not None:
            orig_rom = p_rom.read_bytes()
            assert len(orig_rom) == 0x1000000
            assert orig_rom[0x800000:] == orig_8m, f"{p_rom.name} 8M slice mismatch before patch"
            post_rom = orig_rom[:0x800000] + post_8m
            p_rom.write_bytes(post_rom)
            print(f"[OK] {p_rom.name}: MD5={hashlib.md5(post_rom).hexdigest()} SHA256={hashlib.sha256(post_rom).hexdigest()}")
        p8.write_bytes(post_8m)
        print(f"[OK] {p8.name}: MD5={hashlib.md5(post_8m).hexdigest()} SHA256={hashlib.sha256(post_8m).hexdigest()}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Build & inject SnowModGopLogoDxe into board ROMs")
    ap.add_argument("--board", required=True, help="Board directory name under repo root")
    args = ap.parse_args()

    bdir = ROOT / args.board
    if not bdir.is_dir():
        raise FileNotFoundError(f"Board dir not found: {bdir}")

    with tempfile.TemporaryDirectory(prefix="goplogo_") as tmp:
        pe_bytes = compile_goplogo_efi(pathlib.Path(tmp))
    ffs_bytes = build_goplogo_ffs(pe_bytes)
    print(f"Built SnowModGopLogoDxe: PE={len(pe_bytes)}B, LZMA-FFS={len(ffs_bytes)}B")
    process_board(bdir, ffs_bytes, pe_bytes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
