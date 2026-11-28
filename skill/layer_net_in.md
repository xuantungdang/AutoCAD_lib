# Layer, nét in, kiểu nét

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 0.1–0.3b của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

## 1. Bảng bút (xtended.ctb)
- Bảng bút theo file `xtended.ctb` trên repo (đọc trực tiếp từ file). Khi CTB trên repo thay đổi thì đọc lại và theo file:

| Màu (ACI) | Nét in | Màu in |
|---|---|---|
| 1, 3, 5 | 0.13 mm | đen |
| 2 | 0.40 mm | đen |
| 4 | 0.30 mm | đen |
| 6 | 0.65 mm | đen |
| 7, 8, 9, 124, 140 | 0.09 mm | đen |
| 10–249 | 0.09 mm | in đúng màu |
| 250–255 | 0.09 mm | in xám (đúng màu xám) |

## 2. Layer
- Đặt tên theo mã đối tượng tiếng Anh 4 ký tự: hậu tố **`_H`** = hatch (màu 8), **`_V`** = nét nhìn thấy phía sau/hình chiếu (màu 9). Lớp chính (nét cắt) mang màu theo độ đậm cần in.
- Layer chính hay dùng cho nội thất/kiosk:
  - Kết cấu, tường (nét cắt đậm): `STR` 2 (0.40) · `WALL`, `WALL_BLOK`, `WALL_BRWK`, `WALL_PRTN`, `WALL_PCST`, `WALL_PARP`, `WALL_COA` 4 (0.30) · `ROOF`, `FRWK`, `CHI` 4 · `RETW` 2.
  - Cấu kiện, đồ, hoàn thiện (0.09): `DOOR`, `WINDOW`, `STEL`, `TIMB`, `FURT`, `FLOR`, `FNSH`, `STRC`, `RALG`, `ALUM`, `EQPT`, `LIFT`, `POOL`, `INSU`, `SCRE`, `LNSP` 124 · `GLAS`, `DOOR_GLAS`, `WALL_GLAS`, `SANI*`, `ACON`, `VENT`, `HEA`, `TPL` 140.
  - Trần: `CEIL` 5. Trục: `AXI` 3. Điện: `ELC`, `ELC_LIGH`, `ELC_SWCH`, `ELC_POWR`, `ELC_EQPT`, `ELC_LEDS`, `ELC_WIRE`, `MEVS_EQPT` 10 (in đỏ).
  - Chú thích: `SYBL`, `L_LEG`, `L_LEV`, `TBLK`, `IMG`, `XREF`, `SIGN` 7 · text/dim annotative trên `TXT_ANNO`, `DIM_ANNO`. Không dùng các layer theo tỷ lệ `TXT_1…TXT_5000`, `DIM_1…DIM_5000` (hệ cũ dùng DIMSCALE).
  - Cải tạo: `DEMO` 50, `RENO_DEMO` 40, `RENO_NEW` 10, `SITE_BDG_EX/NEW/DEM`.
  - **`REVN` (đám mây và ghi chú sửa đổi): màu 10, CÓ IN.**
  - Không in: `CST`, `CST_STR` (layer dựng hình), `ANOT_VPRT` (khung viewport), `BORD_H` (biên hatch), `Defpoints`.
  - Sơ đồ màu: `DIA_1…DIA_8`, `AREA_*`. Hiện trạng/quy hoạch: `SITE_*`, `GRD_*`, `LNSP_*`, `TOPO`.
- Không tự đặt layer ngoài danh sách. Nếu thật sự cần layer mới thì đặt theo cùng quy tắc tên/hậu tố và báo Tung.

## 3. Kiểu nét
- CONTINUOUS: nét thấy · CENTER: trục, đường cắt · DASHED: nét khuất phía sau/dưới mặt cắt · DOT: nét khuất phía trước/trên mặt cắt (vd mép trần, dầm phía trên trên mặt bằng) · BATTING: vật liệu cách nhiệt/cách âm · PHANTOM: thoát nước · DASHDOT: màng chống hơi.
- Thoát nước: `DRAN_PL` nước thải (continuous), `DRAN_CL` nước mưa (continuous, xả thẳng ra môi trường dùng CENTER), `DRAN` hệ thoát (phantom), `DRAN_UNI` cống chung (dashed).

## 4. Hiển thị đúng nét đứt, chấm gạch (không để thành nét liền)
Lỗi đã gặp: nét trục, nét khuất, dây điện… in ra thành nét liền. Kiểm tra trên bộ chuẩn đã xác định 5 nguyên nhân; phải xử lý đủ cả 5.

| # | Nguyên nhân | Hậu quả | Cách xử lý |
|---|---|---|---|
| 1 | **Legend master trộn mẫu nét hệ inch (acad.lin) với hệ mm (acadiso.lin)**: `CENTER2` 0.75/0.125, `DOT` 0.25 và một số linetype bind dạng `X-…$0$DASHED` nhỏ hơn mẫu ISO 25,4 lần; nhiều bản bind `X-…$0$TÊN` trùng tên | Chu kỳ nét chỉ vài phần mười mm trên giấy → nhìn như nét liền (trục AXI dùng CENTER2 bị lỗi này) | Sau khi import block/layer từ legend master, chạy script chuẩn hoá `scripts/lt_fix.py`: chỉ giữ mẫu ISO mm, trỏ mọi tên bind về tên gốc, xoá bản thừa |
| 2 | **Mọi layer trong file chuẩn đều để Continuous**, kể cả `AXI`, `DRAN`, `ELC_WIRE`; đối tượng để ByLayer nên ra nét liền | Trục, dây điện, thoát nước liền nét | Trong bản vẽ đang lập (không sửa repo): `AXI` = CENTER, `ELC_WIRE` = DASHED2, `DRAN` = PHANTOM, `DRAN_UNI` = DASHED theo mục 3 file này |
| 3 | **$LTSCALE = 1** với mẫu ISO (DASHED gạch 12,7 mm) | Gạch 12,7 mm trên giấy: đoạn ngắn hơn một chu kỳ (mép trần, nét khuất trong chi tiết) chỉ hiện một gạch → trông như nét liền | `$LTSCALE = 0.3`, `$CELTSCALE = 1`, `$PSLTSCALE = 1`, MSLTSCALE = 1, ltscale từng đối tượng = 1. Trên giấy: DASHED 3,8 / 1,9 mm; CENTER 9,5 / 1,9 / 1,9 / 1,9 mm; CENTER2 5,7 / 0,95 mm |
| 4 | **PLINEGEN tắt** và cung/đường cong xuất từ 3D thành nhiều đoạn ngắn | AutoCAD bắt đầu lại mẫu nét ở mỗi đỉnh → đoạn ngắn hơn một gạch là nét liền | `$PLINEGEN = 1` và bật cờ 128 cho từng LWPOLYLINE. Cung, tròn, elip vẽ bằng ARC/CIRCLE/ELLIPSE hoặc một LWPOLYLINE có bulge, không để hàng trăm LINE ngắn |
| 5 | **Xuất PDF bằng ezdxf (1.4.x)**: bên trong viewport, add-on drawing nhân mẫu nét thêm 1/tỷ lệ viewport trong khi toạ độ đã ở đơn vị giấy (nhân hai lần) | Ở 1:50 gạch dài gấp 50 lần → cả đoạn nằm trong một gạch, in ra nét liền hoặc mất đoạn | Vá trước khi render: `pipeline.RenderPipeline2d.get_vp_ltype_scale = lambda self: 1.0`; dùng `LinePolicy.ACCURATE`, không dùng `SOLID` |

**Quy tắc gán linetype**
- Trục, dây điện, thoát nước: gán theo layer như bảng trên.
- Nét khuất phía sau/dưới (DASHED), nét phía trên mặt cắt như mép trần, dầm (DOT), màng chống hơi (DASHDOT) trên layer cấu kiện: gán linetype **theo đối tượng**. Đây là ngoại lệ duy nhất của quy tắc ByLayer; màu và độ dày vẫn ByLayer.
- Đoạn khuất rất ngắn (< 6 mm trên giấy) dùng DASHED2 để vẫn thấy ít nhất 2 gạch.
- Chỉ dùng tên linetype ISO: CONTINUOUS, DASHED, DASHED2, CENTER, CENTER2, DOT, DASHDOT, PHANTOM, BATTING. BATTING là linetype có shape, phải gửi kèm `ltypeshp.shx`.

**Script chuẩn hoá (chạy sau khi dựng xong, trước khi xuất)**: `scripts/lt_fix.py` trên repo. Chép ra thư mục làm việc rồi chạy `python3 -I lt_fix.py in.dxf out.dxf 0.3`.

- Script đặt ltscale mọi đối tượng về 1. Nếu Tung có chỉ định ltscale riêng cho đối tượng nào thì loại trừ đối tượng đó trước khi chạy.
- MSLTSCALE không ghi được qua DXF bằng ezdxf (mặc định AutoCAD = 1). Ghi vào hướng dẫn bàn giao: mở file trong AutoCAD, kiểm tra `MSLTSCALE = 1`, `PSLTSCALE = 1`, `LTSCALE = 0.3`, rồi `REGENALL`.

**Xuất PDF bằng ezdxf**: dùng `scripts/pdf_render.py` trên repo (đã có bản vá `RenderPipeline2d.get_vp_ltype_scale = 1.0` và `LinePolicy.ACCURATE`). Không tự render bằng add-on drawing khi chưa vá.
Ngoài viewport (paper space) không bị ảnh hưởng. Khi nâng phiên bản ezdxf thì đo lại theo bước kiểm tra dưới đây trước khi bỏ bản vá.

**Kiểm tra trước khi giao**
- Không còn linetype có tổng chu kỳ < 3 (mẫu inch) hoặc tên chứa `$`.
- `AXI`, `ELC_WIRE`, `DRAN` có linetype đúng ở cấp layer; header `$LTSCALE` = 0.3, `$PSLTSCALE` = 1, `$PLINEGEN` = 1; mọi LWPOLYLINE có cờ 128.
- Không có chuỗi LINE ngắn mang linetype không liền (gom thành PLINE/ARC).
- Render PDF thử một tờ có viewport 1:50 và một tờ chi tiết 1:5; phóng ≥ 200 % xem nét trục, nét khuất, dây điện có gạch thật. Đo một nét DASHED: gạch ≈ 3,8 mm, hở ≈ 1,9 mm trên giấy.
