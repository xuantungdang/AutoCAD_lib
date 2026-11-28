# Chuẩn hoá linetype cho bản vẽ theo chuẩn xtended (skill ho-so-cad-trien-khai, file skill/layer_net_in.md mục 4)
# Dùng: python3 -I lt_fix.py in.dxf out.dxf [ltscale=0.3]
import sys, ezdxf
ISO = {  # acadiso.lin (mm): [tổng chu kỳ, gạch(+)/hở(-)...]
    "DASHED":  [19.05, 12.7, -6.35],          "DASHED2": [9.525, 6.35, -3.175],
    "CENTER":  [50.8, 31.75, -6.35, 6.35, -6.35],
    "CENTER2": [28.575, 19.05, -3.175, 3.175, -3.175],
    "DOT":     [6.35, 0.0, -6.35],             "DASHDOT": [25.4, 12.7, -6.35, 0.0, -6.35],
    "PHANTOM": [31.75, 15.875, -3.175, 3.175, -3.175, 3.175, -3.175]}
KEEP = {"BYLAYER", "BYBLOCK", "CONTINUOUS"}
LAYER_LT = {"AXI": "CENTER", "ELC_WIRE": "DASHED2", "DRAN": "PHANTOM", "DRAN_UNI": "DASHED"}
base = lambda n: n.split("$")[-1].upper()
def remap(n):
    if n.upper() in KEEP: return n
    return base(n) if base(n) in ISO else n
def main(src, dst, lts=0.3):
    doc = ezdxf.readfile(src); log = []
    for name, pat in ISO.items():          # 1. mẫu ISO mm, sửa mẫu inch
        lt = doc.linetypes.get(name) if doc.linetypes.has_entry(name) else None
        if lt is None:
            doc.linetypes.add(name, pattern=pat, description=name); log.append("add " + name)
        else:
            cur = [t.value for t in lt.pattern_tags.tags if t.code == 49]
            if [round(v, 3) for v in cur] != [round(v, 3) for v in pat[1:]] and not lt.pattern_tags.is_complex_type():
                lt.setup_pattern(pat); log.append(f"fix {name} {cur} -> ISO")
    for l in doc.layers:                    # 2. layer
        n = LAYER_LT.get(l.dxf.name.upper(), remap(l.dxf.linetype))
        if n != l.dxf.linetype: log.append(f"layer {l.dxf.name}: {l.dxf.linetype} -> {n}"); l.dxf.linetype = n
    for e in doc.entitydb.values():        # 3. entity: tên bind -> ISO, ltscale = 1
        if e.dxf.is_supported("linetype") and e.dxf.hasattr("linetype"):
            e.dxf.linetype = remap(e.dxf.linetype)
        if e.dxf.is_supported("ltscale") and e.dxf.hasattr("ltscale"):
            e.dxf.ltscale = 1.0
        if e.dxftype() == "LWPOLYLINE" or (e.dxftype() == "POLYLINE" and e.is_2d_polyline):
            e.dxf.flags |= 128              # 5. PLINEGEN từng polyline
    used = {l.dxf.linetype.upper() for l in doc.layers} | {e.dxf.linetype.upper() for e in doc.entitydb.values()
            if e.dxf.is_supported("linetype") and e.dxf.hasattr("linetype")}
    for lt in list(doc.linetypes):         # xoá bản bind thừa
        n = lt.dxf.name
        if "$" in n and base(n) in ISO and n.upper() not in used:
            doc.linetypes.discard(n); log.append("purge " + n)
    h = doc.header                          # 4. tỷ lệ nét theo giấy
    h["$LTSCALE"] = lts; h["$CELTSCALE"] = 1.0; h["$PSLTSCALE"] = 1; h["$PLINEGEN"] = 1
    doc.saveas(dst); print(*log, sep=chr(10))
main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 0.3)
