#!/usr/bin/env python3
"""
Fix missing "内存时序与电压手动调节" (Form 0x0081) entry in AMITSE $SPF (FE612B72),
add missing Platform IFR REF to Form 0x0081 on HSGM-X99-PF7, fix Jingsha duplicate QID
and stale ControlPtr, and bump SnowModBrandDxe (-v5.1 -> -v5.2, 12/12/2026 -> 12/13/2026)
across the 16 affected boards.

Usage:
    python tools/fix_spf_form81.py --dry-run
    python tools/fix_spf_form81.py --apply
"""

from __future__ import annotations

import argparse
import json
import pathlib
import struct
import sys
import uuid

import audit_convergence as ac
import audit_dxe_driver as ad
import converge_roms as cr
import x99_bios_localize as xbl

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "common" / "boards.json"

G_PLAT_LE = uuid.UUID(ac.GUID_PLAT).bytes_le
G_BRAND_LE = uuid.UUID(ac.GUID_BRAND).bytes_le

TARGET_BOARDS = [
    "HSGM-X99-PF7",
    "Huananzhi-X99-AD3",
    "Huananzhi-X99-F8D-V2.0",
    "Jingsha-X99-8D3",
    "Jingsha-X99-D8I-PLUS",
    "Jingsha-X99-V1.0",
    "Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS",
    "Jingyue-X99M-PLUS-D3-V4.0",
    "Jingyue-X99M-PLUS-D3-V4.1",
    "Jingyue-X99M-PLUS-D4-V4.1",
    "Koenao-X99-D3M4",
    "Koenao-X99-EV3",
    "Koenao-X99-EV3-V2.0",
    "Koenao-X99D4M4",
    "Koenao-ZX-X99D3-V2.0",
    "Koenao-ZX-X99D3-V2.0-X99D3201",
]


def find_ffs(buf8: bytes, target_guid_le: bytes) -> tuple[int, int, int, bytes]:
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(buf8):
        fv_sub = buf8[fv_s : fv_s + fv_l]
        for fpos, fguid, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if fguid == target_guid_le:
                return fv_s + fpos, ft, fv_sub[fpos + 0x13], fb
    raise KeyError(f"FFS {ac.fmt_guid(target_guid_le)} not found")


def extract_pe_from_body(body: bytes) -> bytes:
    for st, sd in ac.parse_sections(body):
        if st in (0x10, 0x12):
            return sd
    raise ValueError("PE32 section not found in FFS body")


def decode_spf_ffs(fb: bytes) -> tuple[bool, bytes | None, bytes | None, bytes, list[tuple[int, bytes]], bytes]:
    secs = cr.parse_outer_sections(fb)
    lz = next((sd for st, sd in secs if st == 0x02 and len(sd) >= 20 and sd[:16] == ac.GUID_LZMA), None)
    if lz:
        doff = struct.unpack_from("<H", lz, 16)[0]
        pl = lz[doff - 4 :]
        dec = ac.lzma_decompress_efi(pl)
        dsecs = cr.parse_outer_sections(dec)
        sec18 = next(sd for st, sd in dsecs if st == 0x18)
        return True, lz[:20], pl, dec, dsecs, sec18[16:]
    sec18 = next(sd for st, sd in secs if st == 0x18)
    return False, None, None, b"", secs, sec18[16:]


def repack_spf_ffs(
    ft: int,
    attr: int,
    is_lzma: bool,
    lzhdr: bytes | None,
    orig_pl: bytes | None,
    dsecs: list[tuple[int, bytes]],
    new_spf_body: bytes,
) -> bytes:
    sec18_subtype = next(sd[:16] for st, sd in dsecs if st == 0x18)
    new_dsecs = [(st, (sec18_subtype + new_spf_body) if st == 0x18 else sd) for st, sd in dsecs]
    if is_lzma:
        inner_stream = cr.build_sections(new_dsecs)
        comp = cr.lzma_compress_efi_with_hdr(inner_stream, orig_pl)
        hdr = bytearray(lzhdr)
        attr_val = struct.unpack_from("<H", hdr, 18)[0] | 0x01
        struct.pack_into("<H", hdr, 18, attr_val)
        new_body = cr.build_sections([(0x02, bytes(hdr) + comp)])
    else:
        new_body = cr.build_sections(new_dsecs)
    return cr.build_ffs(cr.G_SPF_LE, ft, attr, new_body, state=0xF8)


def scan_plat_ifr_detail(form_pkg: bytes) -> dict:
    qid_counts: dict[int, int] = {}
    max_qid = 0
    f81_tid = None
    ref81 = None
    f4_ref8a_off = None

    pos = 4
    cur_form = None
    scope: list[int] = []
    n = len(form_pkg)
    while pos + 2 <= n:
        op = form_pkg[pos]
        ln = form_pkg[pos + 1] & 0x7F
        sc = bool(form_pkg[pos + 1] & 0x80)
        if ln < 2 or pos + ln > n:
            raise ValueError(f"Corrupt Platform IFR opcode @ 0x{pos:X}")
        if op == 0x01 and ln >= 6:
            cur_form, tid = struct.unpack_from("<HH", form_pkg, pos + 2)
            if cur_form == 0x0081 and f81_tid is None:
                f81_tid = tid
        elif op in (0x05, 0x06, 0x07, 0x0F, 0x1C) and ln >= 12:
            qid = struct.unpack_from("<H", form_pkg, pos + 6)[0]
            qid_counts[qid] = qid_counts.get(qid, 0) + 1
            if qid > max_qid:
                max_qid = qid
            if op == 0x0F and ln >= 15:
                tid, hid = struct.unpack_from("<HH", form_pkg, pos + 2)
                flg, tfid = struct.unpack_from("<BH", form_pkg, pos + 12)
                if cur_form == 0x0004 and tfid == 0x008A and f4_ref8a_off is None:
                    f4_ref8a_off = pos
                if tfid == 0x0081 and ref81 is None:
                    ref81 = {
                        "off": pos,
                        "parent_form": cur_form,
                        "tid": tid,
                        "hid": hid,
                        "qid": qid,
                        "flg": flg,
                    }
        elif op == 0x29 and scope:
            if scope.pop() == 0x01:
                cur_form = None
        if sc:
            scope.append(op)
        pos += ln

    return {
        "qid_counts": qid_counts,
        "max_qid": max_qid,
        "f81_tid": f81_tid,
        "ref81": ref81,
        "f4_ref8a_off": f4_ref8a_off,
    }


def locate_rsrc_hii_entry(pe: bytes, fp_off: int) -> dict:
    pe_off = struct.unpack_from("<I", pe, 0x3C)[0]
    coff = pe_off + 4
    nsec, _, _, _, opt_sz, _ = struct.unpack_from("<HHIIIH", pe, coff)
    opt_off = coff + 20
    magic = struct.unpack_from("<H", pe, opt_off)[0]
    dd_off = opt_off + (112 if magic == 0x20B else 96)
    sec_off = opt_off + opt_sz

    rsrc_hdr_off = None
    rsrc_va = rsrc_vsz = rsrc_ra = rsrc_rsz = 0
    for i in range(nsec):
        so = sec_off + i * 40
        nm = pe[so : so + 8].rstrip(b"\x00")
        if nm == b".rsrc":
            rsrc_hdr_off = so
            rsrc_vsz, rsrc_va, rsrc_rsz, rsrc_ra = struct.unpack_from("<4I", pe, so + 8)
            break
    if rsrc_hdr_off is None:
        raise ValueError(".rsrc section not found in Platform PE")

    found: dict | None = None

    def _walk(dir_off: int) -> None:
        nonlocal found
        if found is not None:
            return
        nn, ni = struct.unpack_from("<HH", pe, rsrc_ra + dir_off + 12)
        for k in range(nn + ni):
            eoff = rsrc_ra + dir_off + 16 + k * 8
            _, eval_ = struct.unpack_from("<II", pe, eoff)
            if eval_ & 0x80000000:
                _walk(eval_ & 0x7FFFFFFF)
            else:
                de_off = rsrc_ra + eval_
                data_rva, data_sz, _, _ = struct.unpack_from("<4I", pe, de_off)
                data_file = rsrc_ra + (data_rva - rsrc_va)
                if data_file <= fp_off < data_file + data_sz:
                    found = {
                        "dd_rsrc_sz_off": dd_off + 2 * 8 + 4,
                        "rsrc_vsz_off": rsrc_hdr_off + 8,
                        "rsrc_vsz": rsrc_vsz,
                        "rsrc_rsz": rsrc_rsz,
                        "de_sz_off": de_off + 4,
                        "data_file": data_file,
                        "data_sz": data_sz,
                    }
                    return

    _walk(0)
    if found is None:
        raise ValueError("HII Resource DataEntry containing form_pkg not found")
    return found


def parse_hii_string_map(pe: bytes) -> dict[int, str]:
    smap: dict[int, str] = {}
    i = 0
    n = len(pe)
    while i < n - 48:
        if pe[i + 3] == 0x04:
            plen = struct.unpack_from("<I", pe, i)[0] & 0xFFFFFF
            hdr_sz, str_off = struct.unpack_from("<II", pe, i + 4)
            if 48 <= hdr_sz <= 96 and hdr_sz == str_off and 64 < plen <= n - i:
                lang_raw = pe[i + 46 : i + hdr_sz]
                if b"\x00" in lang_raw:
                    lang = lang_raw.split(b"\x00", 1)[0].decode("ascii", "ignore")
                    if lang.lower() in ("en-us", "eng", "") and not smap:
                        so = i + str_off
                        end = i + plen
                        sid = 1
                        while so < end:
                            bt = pe[so]
                            if bt == 0x00:
                                break
                            elif bt == 0x14:
                                z = so + 1
                                while z + 1 < end and pe[z : z + 2] != b"\x00\x00":
                                    z += 2
                                smap[sid] = pe[so + 1 : z].decode("utf-16le", "ignore")
                                sid += 1
                                so = z + 2
                            elif bt == 0x15:
                                cnt = struct.unpack_from("<H", pe, so + 1)[0]
                                so += 3
                                for _ in range(cnt):
                                    z = so
                                    while z + 1 < end and pe[z : z + 2] != b"\x00\x00":
                                        z += 2
                                    smap[sid] = pe[so:z].decode("utf-16le", "ignore")
                                    sid += 1
                                    so = z + 2
                            elif bt == 0x21:
                                sid += struct.unpack_from("<H", pe, so + 1)[0]
                                so += 3
                            elif bt == 0x22:
                                sid += pe[so + 1]
                                so += 2
                            elif bt in (0x10, 0x11, 0x12, 0x13):
                                z = pe.find(b"\x00", so + 1, end)
                                if z < 0:
                                    break
                                so = z + 1
                            elif bt == 0x20:
                                so += 4
                            else:
                                break
                        if smap:
                            return smap
                    i += plen
                    continue
        i += 1
    return smap


def insert_pf7_form81_ref(
    buf: bytearray,
    spf_body: bytearray,
) -> list[str]:
    actions: list[str] = []
    _, p_ft, p_attr, p_body = find_ffs(bytes(buf), G_PLAT_LE)
    orig_pe = extract_pe_from_body(p_body)
    form_pkg = ac._extract_plat_form_pkg(orig_pe)
    if form_pkg is None:
        raise ValueError("Platform form_pkg not found")

    info = scan_plat_ifr_detail(form_pkg)
    if info["ref81"] is not None:
        return actions

    insert_off = info["f4_ref8a_off"]
    f81_tid = info["f81_tid"]
    if insert_off is None or f81_tid is None:
        raise ValueError(f"PF7 missing anchor: insert_off={insert_off}, f81_tid={f81_tid}")

    # Verify HelpStrId (0x106D = '[DIMM profile]...') exists in PE strings, else 0
    smap = parse_hii_string_map(orig_pe)
    hid = f81_tid + 2
    if "DIMM profile" not in smap.get(hid, ""):
        hid = 0

    new_qid = max(info["max_qid"] + 1, 0x2852)
    assert new_qid not in info["qid_counts"]
    ref_bytes = struct.pack("<BBHHHHHBH", 0x0F, 0x0F, f81_tid, hid, new_qid, 0x0000, 0xFFFF, 0x00, 0x0081)
    assert len(ref_bytes) == 15

    fp_off = orig_pe.find(form_pkg)
    assert fp_off >= 0 and orig_pe.count(form_pkg) == 1
    rsrc = locate_rsrc_hii_entry(orig_pe, fp_off)
    data_file = rsrc["data_file"]
    data_sz = rsrc["data_sz"]
    assert rsrc["rsrc_vsz"] + 15 <= rsrc["rsrc_rsz"], "Insufficient .rsrc slack in PF7 Platform PE"
    assert orig_pe[data_file + data_sz : data_file + data_sz + 15] == b"\x00" * 15, "Non-zero .rsrc tail slack"
    assert fp_off + len(form_pkg) <= data_file + data_sz

    pe_buf = bytearray(orig_pe)
    pe_ins = fp_off + insert_off
    pe_end = data_file + data_sz
    pe_buf[pe_ins + 15 : pe_end + 15] = orig_pe[pe_ins:pe_end]
    pe_buf[pe_ins : pe_ins + 15] = ref_bytes

    old_fp_len = len(form_pkg)
    new_fp_len = old_fp_len + 15
    assert (struct.unpack_from("<I", pe_buf, fp_off)[0] & 0xFFFFFF) == old_fp_len
    struct.pack_into("<I", pe_buf, fp_off, (0x02 << 24) | new_fp_len)

    pkg_list_len = struct.unpack_from("<I", pe_buf, data_file + 16)[0]
    struct.pack_into("<I", pe_buf, data_file + 16, pkg_list_len + 15)
    struct.pack_into("<I", pe_buf, rsrc["de_sz_off"], data_sz + 15)
    struct.pack_into("<I", pe_buf, rsrc["rsrc_vsz_off"], rsrc["rsrc_vsz"] + 15)
    cur_dd_sz = struct.unpack_from("<I", pe_buf, rsrc["dd_rsrc_sz_off"])[0]
    if cur_dd_sz < rsrc["rsrc_vsz"] + 15:
        struct.pack_into("<I", pe_buf, rsrc["dd_rsrc_sz_off"], rsrc["rsrc_vsz"] + 15)

    new_pe = cr.recompute_pe_checksum(bytes(pe_buf))
    new_plat_body = cr.rebuild_ppm_body_with_pe(p_body, new_pe)
    new_plat_ffs = cr.build_ffs(G_PLAT_LE, p_ft, p_attr, new_plat_body, state=0xF8)
    cr.replace_or_relocate_ffs(buf, G_PLAT_LE, new_plat_ffs)
    actions.append(f"PF7_IFR(+15@0x{insert_off:X},H=0x{hid:04X},Q=0x{new_qid:04X})")

    # Shift $SPF ControlPtr >= insert_off by +15 (deduped by coff) and update IfrInfo Platform FormSet len
    p_pl, p_cb = struct.unpack_from("<II", spf_body, 0x2C)
    pcnt = struct.unpack_from("<I", spf_body, p_pl)[0]
    poffs = struct.unpack_from(f"<{pcnt}I", spf_body, p_pl + 4)
    plat_hidx = None
    for off in poffs:
        hidx, fid = struct.unpack_from("<HH", spf_body, off + 0x08)
        ccnt = struct.unpack_from("<I", spf_body, off + 0x1C)[0]
        if fid == 0x0004 and ccnt > 50:
            plat_hidx = hidx
            break
    assert plat_hidx is not None

    seen_coffs: set[int] = set()
    shifted = 0
    for off in poffs:
        hidx = struct.unpack_from("<H", spf_body, off + 0x08)[0]
        if hidx != plat_hidx:
            continue
        ccnt = struct.unpack_from("<I", spf_body, off + 0x1C)[0]
        for coff in struct.unpack_from(f"<{ccnt}I", spf_body, off + 0x20):
            if coff in seen_coffs:
                continue
            seen_coffs.add(coff)
            cabs = p_cb + coff
            cifr = struct.unpack_from("<I", spf_body, cabs + 0x28)[0]
            ccond = struct.unpack_from("<i", spf_body, cabs + 0x30)[0]
            if cifr >= insert_off:
                if ccond != 0 and cifr + ccond < insert_off:
                    raise RuntimeError(f"PF7 CondPtr crosses insert_off @ cifr=0x{cifr:X} cond={ccond}")
                struct.pack_into("<I", spf_body, cabs + 0x28, cifr + 15)
                shifted += 1
            else:
                if ccond != 0 and cifr + ccond >= insert_off:
                    raise RuntimeError(f"PF7 CondPtr crosses insert_off @ cifr=0x{cifr:X} cond={ccond}")

    p_ifr, p_pil = struct.unpack_from("<II", spf_body, 0x38)
    n_ii = (p_pil - p_ifr) // 8
    updated_len = False
    for si in range(n_ii):
        val = struct.unpack_from("<I", spf_body, p_ifr + si * 8)[0]
        if val == old_fp_len:
            struct.pack_into("<I", spf_body, p_ifr + si * 8, new_fp_len)
            updated_len = True
            break
    assert updated_len, f"PF7 Platform FormSet len {old_fp_len} not found in $SPF IfrInfo"
    actions.append(f"PF7_SPF(shift={shifted},len:{old_fp_len}->{new_fp_len})")
    return actions


def dedup_ref81_qid(buf: bytearray) -> list[str]:
    actions: list[str] = []
    _, p_ft, p_attr, p_body = find_ffs(bytes(buf), G_PLAT_LE)
    orig_pe = extract_pe_from_body(p_body)
    form_pkg = ac._extract_plat_form_pkg(orig_pe)
    if form_pkg is None:
        return actions
    info = scan_plat_ifr_detail(form_pkg)
    ref81 = info["ref81"]
    if ref81 is None:
        return actions
    qid = ref81["qid"]
    if info["qid_counts"].get(qid, 0) <= 1:
        return actions

    new_qid = info["max_qid"] + 1
    while new_qid in info["qid_counts"]:
        new_qid += 1

    fp_off = orig_pe.find(form_pkg)
    assert fp_off >= 0 and orig_pe.count(form_pkg) == 1
    pe_buf = bytearray(orig_pe)
    q_off = fp_off + ref81["off"] + 6
    assert struct.unpack_from("<H", pe_buf, q_off)[0] == qid
    struct.pack_into("<H", pe_buf, q_off, new_qid)
    new_pe = cr.recompute_pe_checksum(bytes(pe_buf))
    new_plat_body = cr.rebuild_ppm_body_with_pe(p_body, new_pe)
    new_plat_ffs = cr.build_ffs(G_PLAT_LE, p_ft, p_attr, new_plat_body, state=0xF8)
    cr.replace_or_relocate_ffs(buf, G_PLAT_LE, new_plat_ffs)
    actions.append(f"DedupQID(0x{qid:04X}->0x{new_qid:04X})")
    return actions


def patch_spf_controls(buf: bytearray, spf_body: bytearray, bak_spf_body: bytes) -> list[str]:
    actions: list[str] = []
    _, _, _, p_body = find_ffs(bytes(buf), G_PLAT_LE)
    plat_pe = extract_pe_from_body(p_body)
    form_pkg = ac._extract_plat_form_pkg(plat_pe)
    assert form_pkg is not None
    info = scan_plat_ifr_detail(form_pkg)
    ref81 = info["ref81"]
    assert ref81 is not None, "Platform IFR REF to Form 0x0081 missing"
    assert info["qid_counts"].get(ref81["qid"], 0) == 1, f"Duplicate QID 0x{ref81['qid']:04X}"

    assert len(spf_body) >= 0x48 and spf_body[:4] == b"$SPF"
    ver, hdrsz = struct.unpack_from("<II", spf_body, 4)
    assert ver == 0x200 and hdrsz == 0x210
    p_pl, p_cb, p_vl, p_ii, p_pil, p_gl, tot = struct.unpack_from("<7I", spf_body, 0x2C)
    assert tot == len(spf_body)

    pcnt = struct.unpack_from("<I", spf_body, p_pl)[0]
    poffs = list(struct.unpack_from(f"<{pcnt}I", spf_body, p_pl + 4))

    p4_info = None
    p81_info = None
    plat_hidx = None
    for idx, off in enumerate(poffs):
        hidx, fid, _, _, pid, par = struct.unpack_from("<6H", spf_body, off + 0x08)
        ccnt = struct.unpack_from("<I", spf_body, off + 0x1C)[0]
        if fid == 0x0004 and ccnt > 50 and p4_info is None:
            plat_hidx = hidx
            p4_info = (idx, off, hidx, pid, ccnt)
        elif fid == 0x0081 and p81_info is None:
            p81_info = (idx, off, hidx, pid, par)

    assert p4_info is not None and p81_info is not None and plat_hidx is not None
    _, p4_off, _, p4_pid, p4_cnt = p4_info
    _, p81_off, _, p81_pid, p81_par = p81_info

    # 1. Repair any stale Platform ControlPtr (e.g. Jingsha-X99-8D3 Form 0x1C last ctrl 0x32833 -> 0x32842)
    seen_coffs: set[int] = set()
    for off in poffs:
        hidx, fid = struct.unpack_from("<HH", spf_body, off + 0x08)
        if hidx != plat_hidx:
            continue
        ccnt = struct.unpack_from("<I", spf_body, off + 0x1C)[0]
        for ci, coff in enumerate(struct.unpack_from(f"<{ccnt}I", spf_body, off + 0x20)):
            if coff in seen_coffs:
                continue
            seen_coffs.add(coff)
            cabs = p_cb + coff
            cifr = struct.unpack_from("<I", spf_body, cabs + 0x28)[0]
            if cifr >= len(form_pkg) or form_pkg[cifr] not in ac.VALID_SPF_IFR_OPS:
                if cifr + 15 < len(form_pkg) and form_pkg[cifr + 15] in ac.VALID_SPF_IFR_OPS:
                    struct.pack_into("<I", spf_body, cabs + 0x28, cifr + 15)
                    actions.append(f"FixCtrlPtr(0x{fid:X}[{ci}]:0x{cifr:X}->0x{cifr+15:X})")
                else:
                    raise RuntimeError(f"Unrecoverable bad ControlPtr Form 0x{fid:X}[{ci}] @ 0x{cifr:X}")

    # 2. Ensure Page 0x0081 PageParentID == Page 0x0004 PageID
    if p81_par != p4_pid:
        struct.pack_into("<H", spf_body, p81_off + 0x12, p4_pid)
        actions.append(f"P81Parent(0x{p81_par:X}->0x{p4_pid:X})")

    # 3. Insert Form 0x0081 CONTROL_INFO into Page 0x0004 if missing
    p4_ctrls = list(struct.unpack_from(f"<{p4_cnt}I", spf_body, p4_off + 0x20))
    has_81 = any(
        struct.unpack_from("<H", spf_body, p_cb + coff + 0x14)[0] == 1
        and struct.unpack_from("<I", spf_body, p_cb + coff + 0x18)[0] == p81_pid
        and struct.unpack_from("<I", spf_body, p_cb + coff + 0x28)[0] == ref81["off"]
        for coff in p4_ctrls
    )
    if not has_81:
        max_seq = 0
        for off in poffs:
            hidx = struct.unpack_from("<H", spf_body, off + 0x08)[0]
            if hidx != plat_hidx:
                continue
            ccnt = struct.unpack_from("<I", spf_body, off + 0x1C)[0]
            for coff in struct.unpack_from(f"<{ccnt}I", spf_body, off + 0x20):
                ckey = struct.unpack_from("<I", spf_body, p_cb + coff + 0x24)[0]
                if (ckey >> 16) == plat_hidx:
                    seq = ckey & 0xFFFF
                    if seq > max_seq:
                        max_seq = seq

        new_ctrl = struct.pack(
            "<16I",
            0, 0, 0, ref81["qid"],
            0, (p4_pid << 16) | 0x0001, p81_pid, 1,
            ref81["hid"], (plat_hidx << 16) | (max_seq + 1), ref81["off"], 0,
            0, 0, 0, ref81["tid"],
        )
        assert len(new_ctrl) == 0x40
        new_ctrl_rel = p_vl - p_cb
        assert new_ctrl_rel % 4 == 0

        insert_idx = p4_cnt
        for i, coff in enumerate(p4_ctrls):
            cifr = struct.unpack_from("<I", spf_body, p_cb + coff + 0x28)[0]
            if cifr > ref81["off"]:
                insert_idx = i
                break

        # Update Page 0x0004 ControlCount and PageList offsets after p4_off
        struct.pack_into("<I", spf_body, p4_off + 0x1C, p4_cnt + 1)
        for idx, off in enumerate(poffs):
            if off > p4_off:
                struct.pack_into("<I", spf_body, p_pl + 4 + idx * 4, off + 4)

        # Insert 4-byte offset in Page 0x0004 ControlList and 64-byte CONTROL_INFO at end of CtrlPool
        list_ins_pos = p4_off + 0x20 + insert_idx * 4
        spf_body[list_ins_pos:list_ins_pos] = struct.pack("<I", new_ctrl_rel)
        ctrl_ins_pos = p_vl + 4  # p_vl shifted +4 due to ControlList insertion above
        spf_body[ctrl_ins_pos:ctrl_ins_pos] = new_ctrl

        # Update header section offsets (+0x30 gets +4; +0x34..+0x44 get +0x44)
        struct.pack_into("<I", spf_body, 0x30, p_cb + 4)
        for h_off, old_v in [(0x34, p_vl), (0x38, p_ii), (0x3C, p_pil), (0x40, p_gl), (0x44, tot)]:
            struct.pack_into("<I", spf_body, h_off, old_v + 0x44)
        assert struct.unpack_from("<I", spf_body, 0x44)[0] == len(spf_body)
        actions.append(f"$SPF_ADD_81(P4=0x{p4_pid:X}[{insert_idx}/{p4_cnt}],P81=0x{p81_pid:X},Q=0x{ref81['qid']:04X})")

    return actions


def bump_brand_pe(buf: bytearray) -> tuple[list[str], bytes | None]:
    actions: list[str] = []
    _, b_ft, b_attr, b_body = find_ffs(bytes(buf), G_BRAND_LE)
    pe = extract_pe_from_body(b_body)
    if b"-v5.2" in pe and b"12/13/2026" in pe and b"-v5.1" not in pe:
        return actions, pe
    c_ver = pe.count(b"-v5.1")
    c_dt = pe.count(b"12/12/2026")
    if c_ver != 4 or c_dt != 1:
        raise ValueError(f"Unexpected SnowModBrandDxe markers: -v5.1={c_ver}, 12/12/2026={c_dt}")
    new_pe = pe.replace(b"-v5.1", b"-v5.2").replace(b"12/12/2026", b"12/13/2026")
    assert len(new_pe) == len(pe)
    new_pe = cr.recompute_pe_checksum(new_pe)
    aud = ad.audit_pe_bytes(new_pe)
    if not aud["passed"]:
        raise AssertionError(f"Brand PE audit failed: {aud['issues']}")
    new_body = cr.rebuild_ppm_body_with_pe(b_body, new_pe)
    new_ffs = cr.build_ffs(G_BRAND_LE, b_ft, b_attr, new_body, state=0xF8)
    cr.replace_or_relocate_ffs(buf, G_BRAND_LE, new_ffs)
    actions.append("Brand(-v5.2,12/13/2026)")
    return actions, new_pe


def check_depex_preserved(bak8: bytes, post8: bytes) -> None:
    bak_depex: dict[bytes, bytes] = {}
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(bak8):
        fv_sub = bak8[fv_s : fv_s + fv_l]
        for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ft != 0xF0:
                for st, sd in cr.parse_outer_sections(fb):
                    if st == 0x13:
                        bak_depex[fg] = sd
                        break
    for fv_s, fv_l, fv_hl, _ in ac.parse_fvs(post8):
        fv_sub = post8[fv_s : fv_s + fv_l]
        for _, fg, ft, fb in ac.iter_ffs(fv_sub, fv_hl):
            if ft != 0xF0 and fg in bak_depex:
                cur_depex = next((sd for st, sd in cr.parse_outer_sections(fb) if st == 0x13), None)
                if cur_depex != bak_depex[fg]:
                    raise AssertionError(f"Dropped/mismatched outer DXE_DEPEX on {ac.fmt_guid(fg)}")


def process_image(
    board: str,
    img_path8: pathlib.Path,
    bak_raw: bytes,
    apply_changes: bool,
) -> bytes | None:
    bak8 = bak_raw[0x800000:] if len(bak_raw) == 0x1000000 else bak_raw
    orig8 = img_path8.read_bytes()
    buf = bytearray(orig8)
    actions: list[str] = []

    # Decode bak & cur $SPF
    _, _, _, b_spf_fb = find_ffs(bak8, cr.G_SPF_LE)
    _, _, _, _, _, bak_spf_body = decode_spf_ffs(b_spf_fb)

    _, s_ft, s_attr, s_fb = find_ffs(bytes(buf), cr.G_SPF_LE)
    s_lzma, s_lzhdr, s_pl, _, s_dsecs, cur_spf_raw = decode_spf_ffs(s_fb)
    spf_body = bytearray(cur_spf_raw)

    # 1. PF7 Platform IFR Form 0x0081 REF insertion + $SPF offset shift (if absent)
    actions.extend(insert_pf7_form81_ref(buf, spf_body))

    # 2. Deduplicate colliding REF 0x0081 QID (e.g. Jingsha 8D3 / V1.0)
    actions.extend(dedup_ref81_qid(buf))

    # 3. Unified $SPF CONTROL_INFO insertion, PageParentID fix, & stale ControlPtr fix
    actions.extend(patch_spf_controls(buf, spf_body, bak_spf_body))

    # Rebuild $SPF FFS if changed
    if bytes(spf_body) != cur_spf_raw:
        new_spf_ffs = repack_spf_ffs(s_ft, s_attr, s_lzma, s_lzhdr, s_pl, s_dsecs, bytes(spf_body))
        cr.replace_or_relocate_ffs(buf, cr.G_SPF_LE, new_spf_ffs)

    # 4. Bump SnowModBrandDxe (-v5.1 -> -v5.2, 12/12/2026 -> 12/13/2026)
    brand_acts, brand_pe = bump_brand_pe(buf)
    actions.extend(brand_acts)

    # 5. Normalize FV PADs and alignment
    actions.extend(cr.normalize_fvs_pads_and_alignment(buf))

    # 6. Full in-memory validation BEFORE touching disk
    post8 = bytes(buf)
    assert len(post8) == 0x800000
    fit_ok, fit_msg = ac.check_fit_and_ucode(post8)
    if not fit_ok:
        raise AssertionError(f"FIT check failed on {img_path8}: {fit_msg}")
    mods, mod_errs = ac.extract_modules(post8)
    if mod_errs:
        raise AssertionError(f"extract_modules errors on {img_path8}: {mod_errs}")
    baks, _ = ac.extract_modules(bak8)
    spf_errs = ac.check_spf_integrity(bak8, post8, baks, mods)
    if spf_errs:
        raise AssertionError(f"check_spf_integrity failed on {img_path8}: {spf_errs}")
    dxe_items = ad.audit_rom_ffs(post8)
    dxe_bad = [it for it in dxe_items if not it["passed"]]
    if dxe_bad:
        raise AssertionError(f"DXE audit failed on {img_path8}: {dxe_bad}")
    loc_res = xbl.verify_localization(post8)
    if not loc_res["passed"]:
        raise AssertionError(f"Localization check failed on {img_path8}: {loc_res['issues']}")
    check_depex_preserved(bak8, post8)
    nv = ac.audit_nvram(bak8, post8, is_def=("_DEF_" in img_path8.name))
    if nv["issues"]:
        raise AssertionError(f"NVRAM check failed on {img_path8}: {nv['issues']}")

    mode = "WRITE" if apply_changes else "DRY"
    if post8 != orig8:
        print(f"[{mode:5s}] {board}/{img_path8.name}: {', '.join(actions)}")
        if apply_changes:
            img_path8.write_bytes(post8)
            rom_path = img_path8.with_name(img_path8.name.replace("_8M.bin", ".ROM"))
            if rom_path.exists():
                assert len(bak_raw) == 0x1000000, f"Expected 16M bak for {rom_path}"
                rom_path.write_bytes(bak_raw[:0x800000] + post8)
    else:
        print(f"[CLEAN] {board}/{img_path8.name}: already converged")

    return brand_pe


def main() -> int:
    ap = argparse.ArgumentParser(description="Fix $SPF Form 0x0081 CONTROL_INFO across 16 boards")
    ap.add_argument("--dry-run", action="store_true", help="Validate in memory without writing")
    ap.add_argument("--apply", action="store_true", help="Write updated ROM/8M/efi files")
    args = ap.parse_args()
    if not (args.dry_run ^ args.apply):
        ap.error("Specify exactly one of --dry-run or --apply")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_board = {b["board"]: b for b in manifest["boards"]}

    total_imgs = 0
    for board in TARGET_BOARDS:
        entry = by_board[board]
        bdir = ROOT / board
        bak_raw = (bdir / entry["bak_file"]).read_bytes()
        primary_brand_pe = None
        for img_name in entry["images"]["all_8m"]:
            total_imgs += 1
            bpe = process_image(board, bdir / img_name, bak_raw, apply_changes=args.apply)
            if img_name == entry["images"]["primary_8m"]:
                primary_brand_pe = bpe

        src_brand = bdir / "src" / "SnowModBrandDxe.efi"
        if src_brand.is_file() and primary_brand_pe is not None:
            if src_brand.read_bytes() != primary_brand_pe:
                mode = "WRITE" if args.apply else "DRY"
                print(f"[{mode:5s}] {board}/src/SnowModBrandDxe.efi ({len(primary_brand_pe)}B)")
                if args.apply:
                    src_brand.write_bytes(primary_brand_pe)

    print(f"\nCompleted {total_imgs} images across {len(TARGET_BOARDS)} boards ({'APPLY' if args.apply else 'DRY-RUN'}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
