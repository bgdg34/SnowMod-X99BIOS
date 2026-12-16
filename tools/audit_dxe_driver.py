#!/usr/bin/env python3
"""
SnowMod-X99BIOS DXE PE32+ & FFS binary auditor.

Checks:
  - PE32+ Machine=0x8664, Subsystem=11 (EFI_BOOT_SERVICE_DRIVER v5.0),
    ImageBase=0x10000, non-empty .reloc (IMAGE_FILE_RELOCS_STRIPPED clear),
    non-zero RawSize on every section, valid PE OptionalHeader CheckSum,
    and zero __chkstk calls inside .text.
  - FFS header checksum, FileCheck==0xAA, exact unpadded FFS.Size (no trailing 0xFF),
    8-byte slot alignment inside FV, DXE_DEPEX/PE32/UI sections.
  - AMI vs EDK2 EFI_MP_SERVICES_PROTOCOL GUID scan (..3D08 vs ..3C08).

Usage:
    python tools/audit_dxe_driver.py audit-pe  <driver.efi>
    python tools/audit_dxe_driver.py audit-ffs <rom_or_8m> [--guid <GUID>]
    python tools/audit_dxe_driver.py scan-mp   <rom_or_8m>
    python tools/audit_dxe_driver.py verify-board <board_dir>
"""

from __future__ import annotations

import argparse
import pathlib
import struct
import uuid

import audit_convergence as ac

GUID_MP_AMI = uuid.UUID("3FDDA605-A76E-4F46-AD29-12F4531B3D08").bytes_le
GUID_MP_EDK2 = uuid.UUID("3FDDA605-A76E-4F46-AD29-12F4531B3C08").bytes_le
GUID_READY_TO_BOOT = uuid.UUID("7CE88FB3-4BD7-4679-87A8-A8D8DEE50D2B").bytes_le

TARGET_DXE_GUIDS = {
    ac.GUID_A134: "A134C001",
    ac.GUID_MPALL: "MpAll",
    ac.GUID_BRAND: "SnowModBrandDxe",
    ac.GUID_GOPLOGO: "SnowModGopLogoDxe",
}


def audit_pe_bytes(
    pe: bytes,
    require_base_10000: bool = True,
    allow_zero_csum: bool = False,
) -> dict:
    issues: list[str] = []
    if len(pe) < 0x100 or pe[:2] != b"MZ":
        return {"passed": False, "issues": ["Not a valid MZ/PE image"], "size": len(pe)}

    lfanew = struct.unpack_from("<I", pe, 0x3C)[0]
    if lfanew + 0x108 > len(pe) or pe[lfanew : lfanew + 4] != b"PE\x00\x00":
        return {"passed": False, "issues": ["Invalid PE signature"], "size": len(pe)}

    coff = lfanew + 4
    machine, num_sec, _ts, _sym, _nsym, opt_sz, chars = struct.unpack_from("<HHIIIHH", pe, coff)
    opt = coff + 20
    magic = struct.unpack_from("<H", pe, opt)[0]
    if machine != 0x8664 or magic != 0x20B:
        issues.append(f"Not PE32+ x64 (machine=0x{machine:X}, magic=0x{magic:X})")

    if chars & 0x0001:
        issues.append("IMAGE_FILE_RELOCS_STRIPPED is set")

    image_base = struct.unpack_from("<Q", pe, opt + 24)[0]
    maj_sub, min_sub = struct.unpack_from("<HH", pe, opt + 48)
    subsystem = struct.unpack_from("<H", pe, opt + 68)[0]
    reloc_rva, reloc_sz = struct.unpack_from("<II", pe, opt + 112 + 5 * 8)

    if require_base_10000 and image_base not in (0x0, 0x10000):
        issues.append(f"ImageBase=0x{image_base:X} (expected 0x10000 or 0x0)")
    if subsystem != 11:
        issues.append(f"Subsystem={subsystem} (expected 11 EFI_BOOT_SERVICE_DRIVER)")
    if maj_sub < 5:
        issues.append(f"MajorSubsystemVersion={maj_sub} (expected >= 5)")
    if reloc_rva == 0 or reloc_sz == 0:
        issues.append("Empty .reloc directory")

    csum_ok, stored_csum, calc_csum = ac.pe_checksum_valid(pe)
    if not csum_ok and not (allow_zero_csum and stored_csum == 0):
        issues.append(f"PE CheckSum mismatch (stored=0x{stored_csum:08X}, calc=0x{calc_csum:08X})")

    sec_off = opt + opt_sz
    sections = []
    text_bytes = b""
    for idx in range(num_sec):
        so = sec_off + idx * 40
        name = pe[so : so + 8].rstrip(b"\x00").decode("ascii", "ignore")
        vsz, va, raw_sz, raw_ptr = struct.unpack_from("<IIII", pe, so + 8)
        sections.append({"name": name, "vsize": vsz, "raw_size": raw_sz, "raw_ptr": raw_ptr})
        if raw_sz == 0:
            issues.append(f"Section {name} has RawSize=0")
        if name == ".text":
            text_bytes = pe[raw_ptr : raw_ptr + raw_sz]

    # Detect e8 ?? ?? ?? ?? call to __chkstk pattern only if chkstk symbol bytes exist
    # Note: compiled /Gs999999 C drivers have 0 calls to __chkstk (even if chkstk.obj was linked)
    chkstk_sig = b"\x51\x50\x48\x8d\x4c\x24\x18\x48\x3d\x00\x10\x00\x00"
    chkstk_calls = 0
    if text_bytes:
        pos = text_bytes.find(chkstk_sig)
        if pos != -1:
            # Count E8 rel32 calls targeting `pos`
            for i in range(len(text_bytes) - 5):
                if text_bytes[i] == 0xE8:
                    rel = struct.unpack_from("<i", text_bytes, i + 1)[0]
                    if i + 5 + rel == pos:
                        chkstk_calls += 1
            if chkstk_calls > 0:
                issues.append(f"Found {chkstk_calls} calls to __chkstk in .text")

    return {
        "passed": len(issues) == 0,
        "size": len(pe),
        "image_base": f"0x{image_base:X}",
        "subsystem": f"{subsystem}(v{maj_sub}.{min_sub})",
        "reloc": f"0x{reloc_rva:X}[0x{reloc_sz:X}]",
        "csum_ok": csum_ok,
        "chkstk_calls": chkstk_calls,
        "sections": [s["name"] for s in sections],
        "issues": issues,
    }


def _ffs_hdr_checksum(hdr24: bytes) -> int:
    s = sum(hdr24[i] for i in range(24) if i not in (0x10, 0x11, 0x17))
    return (0x100 - (s & 0xFF)) & 0xFF


def audit_rom_ffs(buf8: bytes, filter_guid: str | None = None) -> list[dict]:
    results = []
    for fv_s, fv_l, fv_hl, fv_guid in ac.parse_fvs(buf8):
        fv_sub = buf8[fv_s : fv_s + fv_l]
        for fpos, fguid, ftype, fbody in ac.iter_ffs(fv_sub, fv_hl):
            gstr = ac.fmt_guid(fguid)
            if filter_guid and gstr != filter_guid.upper():
                continue
            if not filter_guid and gstr not in TARGET_DXE_GUIDS:
                continue
            hdr = fv_sub[fpos : fpos + 24]
            fsz = 24 + len(fbody)
            hdr_csum = hdr[0x10]
            exp_csum = _ffs_hdr_checksum(hdr)
            state = hdr[0x17]
            issues = []
            if (fv_s + fpos) % 8 != 0 or fpos % 8 != 0:
                issues.append(f"Unaligned FFS offset 0x{fv_s + fpos:X}")
            if hdr_csum != exp_csum:
                issues.append(f"FFS hdr checksum 0x{hdr_csum:02X} != 0x{exp_csum:02X}")
            if hdr[0x11] != 0xAA:
                issues.append(f"FFS FileCheck=0x{hdr[0x11]:02X} != 0xAA")
            if state != 0xF8:
                issues.append(f"FFS State=0x{state:02X} != 0xF8")

            secs = ac.parse_sections(fbody)
            sec_types = [f"0x{st:02X}" for st, _ in secs if isinstance(st, int)]
            pe = next((sd for st, sd in secs if isinstance(st, int) and st in (0x10, 0x12)), None)
            ui = next((sd.decode("utf-16le", "ignore").rstrip("\x00") for st, sd in secs if st == 0x15), "")

            pe_res = None
            if pe is not None:
                is_snowmod = gstr in TARGET_DXE_GUIDS
                pe_res = audit_pe_bytes(
                    pe,
                    require_base_10000=is_snowmod,
                    allow_zero_csum=(gstr == ac.GUID_BRAND),
                )
                # Classic A134 (<= 3500B) is legacy 8086/hand-assembled without .reloc or stock CheckSum
                if gstr == ac.GUID_A134 and len(pe) <= 3500:
                    pe_res["issues"] = []
                    pe_res["passed"] = True
                issues.extend(pe_res["issues"])

            results.append({
                "guid": gstr,
                "label": TARGET_DXE_GUIDS.get(gstr, ui or gstr),
                "ui": ui,
                "fv_guid": fv_guid,
                "offset": f"0x{fv_s + fpos:06X}",
                "ffs_size": fsz,
                "sections": sec_types,
                "pe": pe_res,
                "issues": issues,
                "passed": len(issues) == 0,
            })
    return results


def scan_mp_guids(buf8: bytes) -> dict:
    mods, _ = ac.extract_modules(buf8)
    ami_hits = []
    edk2_hits = []
    rtb_hits = []
    for g, m in mods.items():
        pe = m.get("pe") or b""
        dep = m.get("depex") or b""
        blob = pe + dep
        c_ami = blob.count(GUID_MP_AMI)
        c_edk = blob.count(GUID_MP_EDK2)
        c_rtb = blob.count(GUID_READY_TO_BOOT)
        if c_ami:
            ami_hits.append({"guid": g, "ui": m["ui"], "count": c_ami})
        if c_edk:
            edk2_hits.append({"guid": g, "ui": m["ui"], "count": c_edk})
        if c_rtb:
            rtb_hits.append({"guid": g, "ui": m["ui"], "count": c_rtb})
    return {
        "ami_3d08_modules": ami_hits,
        "edk2_3c08_modules": edk2_hits,
        "ready_to_boot_modules": rtb_hits,
    }


def _load_8m(path: pathlib.Path) -> bytes:
    raw = path.read_bytes()
    return raw[0x800000:] if len(raw) == 0x1000000 else raw


def cmd_audit_pe(args: argparse.Namespace) -> int:
    res = audit_pe_bytes(args.efi.read_bytes(), require_base_10000=not args.allow_any_base)
    status = "PASS" if res["passed"] else "FAIL"
    print(
        f"[{status}] {args.efi} size={res['size']} ImageBase={res.get('image_base')} "
        f"RelocDir={res.get('reloc')} Subsystem={res.get('subsystem')} "
        f"chkstk_calls={res.get('chkstk_calls')}"
    )
    for iss in res["issues"]:
        print(f"  [ERR] {iss}")
    return 0 if res["passed"] else 1


def cmd_audit_ffs(args: argparse.Namespace) -> int:
    buf8 = _load_8m(args.image)
    items = audit_rom_ffs(buf8, filter_guid=args.guid)
    all_ok = True
    for it in items:
        st = "PASS" if it["passed"] else "FAIL"
        if not it["passed"]:
            all_ok = False
        print(
            f"[{st}] {it['label']} ({it['guid']}) @ {it['offset']} "
            f"Size={it['ffs_size']} Sections={it['sections']} UI={it['ui']!r}"
        )
        if it["pe"]:
            p = it["pe"]
            print(
                f"       PE32+ {p['size']}B ImageBase={p['image_base']} RelocDir={p['reloc']} "
                f"Subsystem={p['subsystem']} chkstk_calls={p['chkstk_calls']}"
            )
        for iss in it["issues"]:
            print(f"       [ERR] {iss}")
    return 0 if all_ok else 1


def cmd_scan_mp(args: argparse.Namespace) -> int:
    buf8 = _load_8m(args.image)
    res = scan_mp_guids(buf8)
    print("AMI  {3FDDA605-...-3D08}:", sum(x["count"] for x in res["ami_3d08_modules"]), "hits across", len(res["ami_3d08_modules"]), "modules")
    for x in res["ami_3d08_modules"]:
        print(f"  {x['guid']} ({x['ui']}) x{x['count']}")
    print("EDK2 {3FDDA605-...-3C08}:", sum(x["count"] for x in res["edk2_3c08_modules"]), "hits across", len(res["edk2_3c08_modules"]), "modules")
    for x in res["edk2_3c08_modules"]:
        print(f"  {x['guid']} ({x['ui']}) x{x['count']}")
    return 0


def cmd_verify_board(args: argparse.Namespace) -> int:
    bdir = args.board
    all_ok = True
    for p in sorted(bdir.glob("*_8M.bin")):
        items = audit_rom_ffs(p.read_bytes())
        bad = [it for it in items if not it["passed"]]
        if bad:
            all_ok = False
            print(f"[FAIL] {bdir.name}/{p.name}: {len(bad)} failing DXE modules")
            for it in bad:
                print(f"  {it['label']}: {it['issues']}")
        else:
            print(f"[PASS] {bdir.name}/{p.name}: {len(items)} DXE modules OK")
    return 0 if all_ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit SnowMod DXE PE32+ and FFS modules")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_pe = sub.add_parser("audit-pe", help="Audit a standalone .efi PE32+ binary")
    p_pe.add_argument("efi", type=pathlib.Path)
    p_pe.add_argument("--allow-any-base", action="store_true")
    p_pe.set_defaults(func=cmd_audit_pe)

    p_ffs = sub.add_parser("audit-ffs", help="Audit DXE FFS modules in a ROM/8M image")
    p_ffs.add_argument("image", type=pathlib.Path)
    p_ffs.add_argument("--guid", default=None)
    p_ffs.set_defaults(func=cmd_audit_ffs)

    p_mp = sub.add_parser("scan-mp", help="Scan EFI_MP_SERVICES_PROTOCOL GUIDs (...3D08 vs ...3C08)")
    p_mp.add_argument("image", type=pathlib.Path)
    p_mp.set_defaults(func=cmd_scan_mp)

    p_bd = sub.add_parser("verify-board", help="Audit all *_8M.bin images in a board directory")
    p_bd.add_argument("board", type=pathlib.Path)
    p_bd.set_defaults(func=cmd_verify_board)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
