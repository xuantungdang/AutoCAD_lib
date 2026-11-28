# Chú thích, tag, ký hiệu, mũi tên

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 2 và 2b của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

Hình chuẩn để đối chiếu: `img/mui_ten_leader.png` (mũi tên leader), `img/ky_hieu_mat_cat.png` (ký hiệu mặt cắt/mặt đứng).

## 1. Chú thích (tag mã, ghi chú có leader)
- Ưu tiên đặt chú thích ở **khoảng trống ngoài hình vẽ**, theo "làn" (trên/dưới/trái/phải). Không đè lên hình, dim, ký hiệu trục, cao độ hay chú thích khác.
- Leader của tag phải **dừng ở điểm neo giữa cạnh bong bóng** (trái/phải/trên/dưới), không đâm vào trong bong bóng.
- **Đầu leader của mọi tag** (tag vật liệu, tag đồ FUR / SAN / EQU / ACC / LIT, FF, cửa, trần…) dùng mũi tên `User-R-Angle-1` của legend master, đặt chạm vào đối tượng/bề mặt được chỉ. **Không dùng chấm tròn hay vòng tròn nhỏ** ở đầu leader.
  - **Chiều mũi tên:** đỉnh nằm ở đầu leader, chạm đối tượng; hai ngạnh mở ngược theo thân leader về phía tag (hình "<" khi tag nằm bên phải). Không để ngạnh xòe ra phía ngoài đối tượng (hình "—<" ngược).
  - **Kích thước:** tổng chiều cao hai ngạnh (khoảng cách giữa hai đầu ngạnh, đo vuông góc với thân leader) **bằng 1/3 chiều cao nền tag**. Block gốc có chiều cao hai ngạnh ≈ 1,8 × arrow size, nên arrow size = chiều cao nền tag trên giấy / 3 / 1,8 (vd nền tag cao 3,6 mm → arrow size ≈ 0,67). Dùng chung một arrow size cho mọi leader tag và ghi chú trong hồ sơ, khai báo trong mleader style annotative.
- Leader có thể gấp khúc: đoạn thẳng đứng/ngang từ điểm chỉ ra rồi vào điểm neo. Các leader không được cắt nhau và không cắt qua chữ của chú thích khác. Chú thích sắp theo thứ tự vị trí điểm chỉ; nếu trùng thì xếp bậc thang.
- Ghi chú dài thì xuống dòng (≈ 45 mm trên giấy). Không để một dòng kéo dài làm tràn viewport.
- **Mũi tên phải lấy đúng block trong `xtended_legend_master`**, không tự vẽ và không dùng mũi tên mặc định của AutoCAD (closed filled, dot, open…):
  - Đầu leader (tag, ghi chú) và mũi tên SLOPE: block `User-R-Angle-1` (bản trong master: `X-SDN-Ceiling$0$User-R-Angle-1`). Hình: 2 ngạnh tam giác tô đặc tách rời, mở từ 45° đến 60° so với trục, không phải tam giác kín. Gán block này làm arrowhead của mleader style và DIMLDRBLK của dimstyle, annotative; cỡ mũi tên theo tỷ lệ 1/3 chiều cao nền tag (xem quy định đầu leader của tag phía trên).
  - Điểm chuẩn lát gạch, hướng lát, mũi tên thứ tự ốp: block `DA-START POINT` (cùng kiểu mũi tên 2 ngạnh, màu đỏ).
  - Cần mũi tên ở chỗ khác (đường dẫn, hướng mở, chiều dốc…) thì vẫn chèn block `User-R-Angle-1`, không vẽ tay bằng LINE/PLINE.
- Leader gấp khúc dùng một MLEADER (hoặc LEADER) nhiều đỉnh, không ghép từ nhiều LINE rời.

## 2. Hệ tag & ký hiệu theo legend master xtended
Dùng đúng block của `xtended_legend_master` (chuyển sang annotative, SKILL.md mục 3.4). Nền tag là SOLID xám nhạt ACI 254, viền mảnh, chữ in hoa 1,8 mm theo font đã chọn (SKILL.md mục 3.3), attribute mã.

**Tag đối tượng (ITEM NUMBER)**

| Block | Hình | Mã | Đối tượng | Bảng tra |
|---|---|---|---|---|
| `DA-FUR-INDICATOR` | Chữ nhật bo góc, nền xám | FUR-xx | Đồ rời (loose furniture) | Furniture schedule + danh mục đồ rời có ảnh |
| `DA-SAN-INDICATOR` | Viên thuốc (2 đầu bán nguyệt), nền xám | SAN-xx | Thiết bị vệ sinh, chậu/vòi bếp | Sanitary ware schedule |
| `DA-EQU-INDICATOR` | Cờ mũi nhọn phải, nền xám | EQU-xx | Thiết bị điện, gia dụng (hút mùi, bếp từ, TV…) | Equipment schedule |
| `DA-ACC-INDICATOR` | Bát giác dẹt (vát 4 góc), nền xám | ACC-xx | Phụ kiện | Accessories schedule |
| `DA-LIT-INDICATOR` | Chữ nhật góc vuông **có viền mảnh**, nền trắng (wipeout), không tô xám | LIT-xx | Đèn: LIT-01…09 chiếu sáng chung (downlight, spot, step, LED dây); LIT-10 trở đi đèn trang trí (thả, tường, bàn, sàn) | Lighting schedule |
| `DA-FNSH-INDICATOR` | Chữ nhật góc vuông, nền xám | Mã vật liệu theo hệ đã chọn (FIN-xxx hoặc ST/WD/PT/MTL/TL/WC/GL-xx), COL-xx, GP-xx | Vật liệu hoàn thiện, màu tham chiếu, graphic | Material takeoff (file vat_lieu_thong_ke.md) |

- **Tag LIT phải hiển thị đường bao.** Block `DA-LIT-INDICATOR` trong legend master hiện chỉ có wipeout không viền nên khi in mất khung. Khi dùng phải bổ sung polyline kín trùng biên wipeout trong block (nét mảnh, ByLayer). Không xử lý bằng cách bật WIPEOUTFRAME, vì biến này làm hiện viền của mọi wipeout khác trên bản vẽ. Phân biệt với tag vật liệu: LIT nền trắng có viền, tag vật liệu nền xám.

**Ký hiệu tham chiếu (REFERENCE SYMBOL)**
- `KZ-ANNO-LEGN`: vòng tròn đôi chia ngang. Trên là số chi tiết (W01 hoàn thiện tường, P01 vách ngăn, có thể thêm a/b), dưới là số tờ.
- `KZ-FF-CODE`: ô vuông nền xám chia ngang. Trên là FF01 (đồ gỗ đóng / fit-out furniture) hoặc STA1 (cầu thang), dưới là số tờ. Đồ đóng dùng FF, không dùng CW.
- `DA-DOOR-TYPE`: chữ nhật nền xám, mã cửa (D1…) + số tờ chi tiết; dạng chỉ số cửa (D10) khi không dẫn tờ.
- `DA-SECT-ELEV-REF`: ký hiệu mặt cắt/mặt đứng, số hình + số tờ. Ký hiệu mặt cắt chỉ hiện trên mặt bằng kích thước & cửa và mặt bằng nội thất.
  - **Phần tô của tam giác hướng nhìn phải phủ kín toàn bộ vùng giữa các cạnh tam giác ngoài và vòng tròn**, sát mép viền, không offset lùi vào trong để lại khe trắng giữa viền và phần tô. Block trong legend master đang tô lùi vào (có khe), khi dùng phải vẽ lại biên hatch trùng đúng cạnh tam giác và cung tròn. Phần tô này **được phép dùng SOLID đen** (ngoại lệ của quy định cấm SOLID đen, SKILL.md mục 3.7). Áp dụng cho cả ký hiệu mặt cắt trên mặt bằng và ký hiệu mặt đứng 4 hướng.
- Tag mặt đứng: vòng tròn + mũi tên hướng nhìn (vd F-04), dưới là số tờ.
- Ô tham chiếu trong bảng DESCRIPTION: chi tiết vách kính, tường trang trí, hoàn thiện tường.

**Sàn, trần, MEP**
- Cao độ sàn `KZ-LEVEL-PLAN-INDICATOR`: "FFL ±0.000"; khi chưa chốt thì ghi "FFL BY ARC". Giật cấp sàn/trần: `DA-LEVEL-CHANGE-INDICATION-*` (vd -20). Độ dốc sàn: "i=1%". Sàn hiện trạng: tag EXF.
- Điểm chuẩn lát gạch và hướng lát sàn gỗ: ký hiệu đỏ của legend. Viên khởi điểm có hatch chéo kèm điểm chuẩn.
- Nẹp inox, len chân tường (SK.01a,b, H=150), phễu thu sàn: dùng ký hiệu FLOOR của legend kèm tag vật liệu.
- Tag trần `DA-CEILING TYPE` (layer CEIL, màu 5): vòng tròn chia ngang, trên là mã trần (CL1 thạch cao sơn nước, CL2 thạch cao chống ẩm, ARC = trần kiến trúc), dưới là H = cao độ trần (hoặc SLOPE). Tag chỉ thẳng vào vùng trần. Có ký hiệu nắp thăm trần (A/P) và shadow line.
- Ổ cắm, công tắc: ký hiệu MEP của legend; mỗi ổ ghi cao độ "H=400", ổ đa chuẩn "U", có USB "U+USB", nhóm ổ ghi một cao độ chung; công tắc đánh số S1, S2… nối với đèn; LC = điều khiển chiếu sáng; tủ điện chính MDB. Điều hòa, quạt hút, miệng gió cấp/hồi (S/R), nắp thăm, wifi, camera theo AIR LEGEND.

**Quy tắc chung**
- Mã dạng `TIỀN TỐ-số` (vd FUR-01, FIN-151a, ST-01). Một loại đối tượng chỉ một tiền tố. Đồ lặp lại dùng chung một mã, ghi số lượng.
- Mặt bằng nội thất: tag dồn ra ngoài tường, xếp cột. Mặt đứng phòng: tag ở dải trên gần trần, leader thẳng đứng. Mặt bằng lát sàn: một tag cho cả vùng, kèm bảng takeoff có ảnh mẫu trên cùng tờ.
- Chi tiết đồ gỗ: tag vật liệu đặt thẳng lên mặt vật liệu, không cần leader khi đủ chỗ. Mỗi mặt nhìn chỉ tag mỗi vật liệu một lần, kèm bảng Material Takeoff riêng của món đồ.
- Ghi chú sửa đổi: layer REVN (màu 10, có in), khung đỏ, chữ đỏ, mở đầu `YYMMDD – nội dung`, đặt góc dưới phải tờ. Ghi chú nội bộ ("check lại…") phải xoá trước khi phát hành.
