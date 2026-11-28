# Mẫu hồ sơ DD nội thất nhà nhiều tầng

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 7c của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

Đọc file này khi lập bộ thiết kế phát triển (DD) nội thất nhà nhiều tầng.

Bổ sung cho file mau_can_ho_cai_tao.md (căn hộ cải tạo): file này là mẫu bộ thiết kế phát triển (DD) nội thất nhà nhiều tầng, đi theo chủ đề mặt bằng và gói chi tiết theo phòng/cấu kiện. Hệ tag, legend, FIN, CL, LIT theo file tag_ky_hieu.md và vat_lieu_thong_ke.md; dim theo SKILL.md mục 3.8 và file dim.md.

## Nguyên lý
1. **Một nền, nhiều lớp chủ đề.** Mỗi tầng một nền mặt bằng (cùng lưới trục, dim tổng, vị trí viewport, ký hiệu mặt đứng); chỉ thay lớp thông tin. Lật các tờ cùng tầng thấy hình đứng yên, chỉ thông tin đổi.
2. **Số tờ mang cấu trúc:** hàng trăm = loại bản vẽ, hàng chục = tầng/phòng/loại cấu kiện, chừa chỗ chèn tờ không phải đánh lại số.
3. **Tỷ lệ giảm theo thứ bậc**, mỗi bậc một nhóm tờ: key plan 1/2500 → mặt bằng tầng 1/75 → mặt đứng, cầu thang 1/50 → vệ sinh, đồ gỗ, cửa 1/25 → trần 1/10 → sàn 1/5.
4. **Gói theo phòng cho khu ướt:** mỗi WC một gói 1/25 đủ mọi lớp chủ đề + mặt đứng.
5. **Thông tin chưa chốt ghi rõ, không bỏ trống:** ghi chú REVN cỡ lớn "ĐANG PHỐI HỢP VỚI TƯ VẤN MEP" trên tờ ổ cắm, khung LƯU Ý trên RCP; tag ARC cho phần thuộc kiến trúc.
6. **Tờ thống kê là tờ bản vẽ:** đồ gỗ (FF) và cửa (D) mỗi món một tờ: hình chiếu + ảnh phụ kiện + dải dữ liệu đáy tờ.
7. **Song ngữ thống nhất cả bộ:** ghi chú chung, legend, chú thích lớp cấu tạo, dải dữ liệu FF/cửa.

## Tổ chức bộ và đánh số
Giữ khung số K04 (file khung_ten_sheet_set.md), mượn logic nhóm. Gợi ý cho nhà nhiều tầng:

| Nhóm | Số tờ gợi ý | Tỷ lệ | Nội dung |
|---|---|---|---|
| Chung | A001 bìa · A002 danh mục · A003 legend & ghi chú chung · A004 key plan | – / 1/2500 | Key plan tô nổi công trình trong tổng mặt bằng |
| Mặt bằng tầng | A1TC: T = tầng (1, 2, 3, 4 = áp mái), C = chủ đề 0–9 | 1/75 | Mỗi tầng tối đa 10 tờ chủ đề trên cùng nền |
| Mặt đứng | A2xx | 1/50 | Số hình liên tục cả nhà, 2–4 hình/tờ |
| Mặt cắt | A3xx | 1/50 | Mặt cắt toàn nhà, cầu thang |
| Gói vệ sinh | A40x–A44x: chục = phòng, đơn vị = tờ trong gói | 1/25 | Mặt bằng đủ chủ đề + mặt đứng |
| Cấu kiện | A45x cầu thang · A46x–A47x đồ đóng, vanity, khung cửa thang máy | 1/50, 1/25 | Mỗi mã FF một tờ |
| Chi tiết rời | A48x sàn · A49x trần | 1/5, 1/10 | Chuyển tiếp vật liệu sàn, len chân, bậc trần, hộp rèm, shadow line |
| Bảng thống kê | A9xx (cửa, vật liệu, thiết bị, đèn) | 1/25 | Mỗi mã cửa một tờ |

Hồ sơ ít tờ hơn vẫn giữ nguyên tắc chục = nhóm, đơn vị = tờ; ghi sơ đồ đánh số vào tờ danh mục.

## Bộ 10 mặt bằng chủ đề trên cùng một nền

| C | Tên | Thể hiện | Nền | Legend trên tờ |
|---|---|---|---|---|
| 0 | Kích thước & cửa | Tường, cột, cửa + tag D, dim thông thủy, tên phòng + diện tích, ký hiệu mặt đứng, tag ARC | Đậm | – |
| 1 | Nội thất | Đồ rời, đồ đóng, tag FF/FUR/SAN/EQU | Đậm | ITEM NUMBER |
| 2 | Lát sàn | Hatch vật liệu, dim chia ô, FFL, giật cấp, dốc, điểm chuẩn + hướng lát, tag FIN, tag len, callout chi tiết sàn | Đậm | FLOOR |
| 3 | Ốp tường | Tag vật liệu theo từng mặt tường (W01…) xếp sát mép tường | Đậm | FINISHING MATERIAL |
| 4 | Đèn trang trí | Đèn gắn tường, bàn, sàn, đồ (LIT-10 trở đi) trên nền nội thất | **Xám mờ** | LIGHTING + DECOR |
| 5 | Ổ cắm, data | Ổ cắm, data, cao độ H; ghi chú phối hợp MEP khi chưa chốt | Xám mờ | MEP |
| 6 | Cao độ trần | Hình trần giật cấp, tag CL + cao độ, dim bậc trần, tag phào | Đậm | CEILING |
| 7 | Đèn – công tắc | Đèn trần + công tắc + cung dây nối (nét đứt) | Xám mờ | LIGHTING |
| 8 | Định vị đèn | Như tờ 7 nhưng bỏ dây, thêm dim định vị từng đèn | Xám mờ | LIGHTING |
| 9 | RCP | Tổng hợp trần + đèn + miệng gió S/R + điều hòa + quạt hút + nắp thăm + wifi + camera | Đậm | LIGHTING + DECOR + AIR |

- **Khóa nền:** một file nền (xref) mỗi tầng; các layout dùng chung viewport, cùng tâm, cùng tỷ lệ. Lớp chủ đề bật/tắt bằng VP Freeze; nền phụ đổi xám bằng VP override (màu 250–253), không vẽ lại.
- **Tách "đặt đèn" khỏi "nối đèn":** tờ 7 trả lời công tắc nào điều khiển đèn nào, tờ 8 trả lời đèn nằm ở đâu. Ghi chú trên mỗi tờ: vị trí theo tờ 8, mạch theo tờ 7, RCP chỉ tổng hợp.
- **Legend riêng theo chủ đề** ở góc trên phải vùng vẽ, chỉ chứa ký hiệu của chủ đề (trích từ legend tổng).
- Chủ đề nào không dùng thì ghi rõ trong danh mục, giữ nguyên số các chủ đề còn lại.

## Đặt ghi chú, tag để không che hình (nguyên tắc chung)
- Vùng đồng tâm cố định, từ ngoài vào: bong bóng trục → dim tổng → dim chuỗi → làn tag → hình. Bong bóng trục chỉ ở cạnh trên và trái; cạnh phải, dưới dành cho làn tag và tên hình.
- Trong hình chỉ có: tên phòng + diện tích (2 số lẻ), dim trên trục đối xứng, FFL, tag trực tiếp lên đối tượng (ARC, D, EQU). Phòng quá nhỏ: tên ra ngoài, chữ trên đường gạch + leader.
- Làn tag: cột thẳng, căn mép, cách đều, thứ tự theo vị trí đối tượng; leader thẳng góc, gấp tối đa 1 lần; mũi tên dừng trong vùng được chỉ (đỉnh nằm trên bề mặt đối tượng, cùng nghĩa "chạm đối tượng" ở tag_ky_hieu.md), không chạm ranh vùng; leader không cắt chữ hay leader khác. Tag trần CL + cao độ cũng xếp cột hai bên.
- Phân tầng độ xám: tường cắt đen đậm → cấu kiện nét mảnh → đồ rời, cảnh quan xám nhạt → nền tag xám.
- Mặt đứng: làn tag → làn dim đứng → hình; CL/FFL mép phải; dim cục bộ trong mảng tường trống.
- Đồ gỗ: ghi chú VN/EN/mã xếp cột lề trái; đường mốc có tên CEILING, FLOOR FINISH kéo qua hình; tag EQU đặt thẳng lên thiết bị.
- Chi tiết cấu tạo: ghi chú dạng lược, các lớp đúng thứ tự, một trục đứng thả mũi tên xuống từng lớp; FFL ở đầu đường mốc ngoài hình.
- Ký hiệu mặt đứng đặt ở khoảng trống ngoài phòng, hai hướng đối nhau ghép cặp; callout chi tiết bong bóng ở vùng trống gần nhất, nét chỉ ngắn.
- Thứ tự thao tác: hình + trục + dim tổng → tên phòng, ký hiệu, tag trực tiếp → dim trong hình (tránh chữ) → làn tag → rà và sửa bằng đổi làn/gấp leader, không thu nhỏ chữ.

## Chi tiết đặt chú thích theo loại tờ
**Làn tag**
- Tag xếp cột thẳng đứng, căn mép theo một đường, cách đều (tâm–tâm ≈ 1,3–1,5 lần chiều cao nền tag). Cột trái căn mép phải, cột phải căn mép trái, để leader cùng xuất phát từ một đường.
- Thứ tự tag trong cột = thứ tự vị trí đối tượng; leader song song, không cắt nhau. Không leader xiên, trừ khi chỉ vào đối tượng tròn/vát.
- Mũi tên dừng trong bề mặt được chỉ, cách mép vài mm; tag vật liệu sàn/tường chỉ vào giữa vùng. Mỗi vùng vật liệu một tag; vùng lặp chỉ tag một lần ở vùng gần làn nhất.
- Cột tag cách đường bao công trình ≥ 5 mm giấy; leader được băng qua tường, sân vườn, không băng qua chữ. Cạnh nào nhiều lớp dim thì đẩy tag sang cạnh khác.
- Hình tag khác nhau theo loại (file tag_ky_hieu.md) nên được xếp lẫn trong cùng cột theo cao độ. Phòng nhiều cấp trần: mỗi cấp một tag CL, xếp liền nhau theo thứ tự trong ra ngoài.

**Tên phòng**: nền chữ có wipeout để ngắt nét trục đi qua; luôn cách mọi nét ≥ 2 mm.

**Mặt đứng phòng (1/50)**
- Số hình liên tục toàn nhà. Cạnh dưới: chuỗi đoạn → tổng → bong bóng trục dưới cùng, khớp trục mặt bằng. Leader tag băng ngang qua làn dim, đi giữa hai số.
- Key plan nhỏ góc dưới phải tờ đánh dấu vị trí hình chiếu.
- Đèn tường: ký hiệu đèn + tag LIT có viền và leader ngắn. Tranh, giấy dán tường ở DD có thể chèn ảnh, đặt trên layer `IMG` riêng để tắt khi in thi công; nén ảnh.

**Chi tiết đồ gỗ**
- Ghi chú 3 dòng VN / EN / ô mã, leader xuất phát ngay dưới dòng chữ cuối. Nhãn chức năng (NGĂN KÉO, CỐ ĐỊNH) viết trên mặt ngăn, không leader.
- Ảnh phụ kiện đặt dưới hình chiếu, ngoài khung hình, nối leader nét đứt gấp khúc tới đúng chỗ dùng; ảnh không khung, không đè hình. Mũi tên hướng nhìn nhỏ trên top view.

**Chi tiết cấu tạo (1/5, 1/10)**
- Ghi chú dạng lược: các lớp xếp từ trên xuống đúng thứ tự (hoàn thiện → vữa → chống thấm → BTCT), mỗi lớp 2 dòng song ngữ + mã, dòng kẻ dưới mỗi lớp, một trục đứng thả mũi tên. Cột ghi chú căn phải khi ở bên phải hình, căn trái khi ở bên trái.
- Chữ trên hatch chỉ khi hatch thưa; hatch dày thì wipeout hoặc đưa ra ngoài. Phạm vi từng vật liệu ghi bằng đường phân đoạn có nhãn dưới hình.

**Ký hiệu và tên hình**: callout chi tiết nét chỉ ngắn, không kéo qua phòng khác; tag ARC, D đặt giữa nhịp đối tượng, không leader. Tên hình: bong bóng (số hình / số tờ, FIELD) + tên in hoa đậm gạch chân + tỷ lệ; góc dưới phải vùng vẽ ở mặt bằng, dưới tâm hình ở mặt đứng, chi tiết.

**Bố cục tờ**: vị trí cố định cho tờ cùng loại (hình, legend chủ đề góc trên phải, tên hình góc dưới phải; khoảng giữa dành cho ghi chú phối hợp, sửa đổi). Tờ nhiều hình xếp lưới thẳng hàng: hình cùng tỷ lệ cùng hàng chung đường đáy, chung tâm, khoảng cách đều; các mặt bằng trong một gói cùng khung nhìn. Lề trắng quanh hình ≥ 10 mm, không lấp đầy bằng ghi chú.

## Gói vệ sinh (1/25)
- WC nhỏ (3 tờ): tờ 1 kích thước & cửa, nội thất (SAN, VAC), lát sàn (lưới gạch, điểm chuẩn, dốc về phễu, FIN, len), ốp tường · tờ 2 đèn, công tắc & định vị đèn, RCP (khung LƯU Ý cho điểm chưa chốt) · tờ 3 mặt đứng 01–04. WC lớn tách 2 mặt bằng/tờ; WC rất nhỏ ghép 6–8 hình/tờ.
- Ký hiệu mặt đứng đặt trên hình kích thước & cửa của gói, ngoài lớp dim ngoài cùng. Ranh giới phạm vi công việc nét đứt xám đậm chạy sát mặt ngoài tường, không trùng nét tường.

## Tờ đồ gỗ và tờ cửa
- Đồ gỗ (1–2 món/tờ): TOP VIEW trên · FRONT VIEW giữa · SECTION, BACK/SIDE bên phải, dóng thẳng, nét gióng nét đứt · hình phóng to (MVIEW) cạnh hình gốc · dải dữ liệu đáy tờ song ngữ: MÃ / KÍCH THƯỚC TỔNG (W/D/H) / MÔ TẢ (vật liệu kèm mã) / GHI CHÚ / VỊ TRÍ (CODE / OVERALL DIMENSION / DESCRIPTION / LEGEND / LOCATION), ảnh phụ kiện dưới hình nối leader nét đứt, tiếp theo Material Takeoff theo file mau_can_ho_cai_tao.md.
- Cửa: mỗi mã một tờ (biến thể a/b ghép chia đôi). TOP VIEW trên; VIEW A / VIEW B đặt tên theo phòng nhìn ra (vd "VIEW A (HÀNH LANG)"). Dải dữ liệu: MÃ CỬA · MÔ TẢ · CÁNH · KHUÔN · GHI CHÚ. Ma trận phụ kiện 8 cột cố định: TAY NẮM · KHÓA/CHỐT · BẢN LỀ · TAY CO · GIOĂNG · CHẶN CỬA · MẮT THẦN · RAY TRƯỢT (HANDLE, LOCK/LATCH, HINGE, CLOSER, SEAL, STOP, VIEWER, SLIDING TRACK) + SỬA ĐỔI; mỗi ô ảnh, mã hàng, hãng + màu; không dùng ghi "-", không bỏ cột.

## Quản lý sửa đổi
- Đám mây `REVN` bám sát vùng đổi, không khoanh cả hình trừ khi cả hình được vẽ lại. Bảng sửa đổi: LẦN · NGÀY · NỘI DUNG · NGƯỜI VẼ + ngày phát hành đầu; mỗi lần phát hành ghi nội dung đổi, không để "----".
- Rev khung tên = hậu tố số tờ (nếu có) = dòng cuối bảng sửa đổi = tên file PDF, lấy từ một property của sheet set.

## Lỗi điển hình cần tránh
| Lỗi | Cách làm đúng |
|---|---|
| Số hình để "X", số tờ để "-" trên tên hình, callout | View label, callout là FIELD; kiểm tra trước khi xuất |
| Rev khung tên khác bảng sửa đổi, tên file; dòng sửa đổi không ghi nội dung | Một nguồn property; ghi nội dung cụ thể |
| Lỗi chính tả trong danh mục, bảng; tiêu đề cột bị cắt | Kiểm tra chính tả trên text trích từ PDF; cột đủ rộng |
| Tiền tố dùng trên bản vẽ không có trong legend (vd MO phào, DC trang trí, VAC vanity) | Mọi tiền tố có trong legend và có bảng gốc (file vat_lieu_thong_ke.md) |
| Diện tích phòng 4 số lẻ; tờ legend, danh mục ghi tỷ lệ | 2 số lẻ; tờ không tỷ lệ ghi "-" |
| Tag đèn trên mặt đứng nổi không leader, nền trắng đè mảng tường | Tag LIT có viền + leader ngắn |
| Số dim trùng tâm đèn chùm, ký hiệu; leader cắt nhau ở khu chật | Đẩy số lệch tâm; xếp bậc thang hoặc đổi làn |
| FFL ±0.000 lặp ở mọi phòng cùng cao độ | Chỉ ghi ở phòng khác cao độ hoặc một lần mỗi vùng liền |
| Nhiều tờ đèn/trần chồng thông tin, không nói tờ nào quyết định | Ghi chú tờ quyết định vị trí / mạch; RCP chỉ tổng hợp |
| Ảnh màu trong mặt đứng không tách layer | Layer `IMG` riêng, nén ảnh |

## Checklist khi lập bộ DD theo file này
- [ ] Có sơ đồ đánh số theo nhóm, chừa chỗ chèn tờ; chủ đề bỏ ghi rõ trong danh mục.
- [ ] Mặt bằng cùng tầng chung nền xref, viewport, trục, dim tổng; tờ MEP/đèn nền xám mờ; mỗi tờ có legend chủ đề.
- [ ] Mặt đứng số liên tục, có key plan, CL/FFL, trục khớp mặt bằng.
- [ ] Mỗi WC có gói 1/25; tờ FF đủ hình chiếu + ảnh + dải dữ liệu + takeoff; tờ cửa có View A/B theo phòng + ma trận 8 cột.
- [ ] Chi tiết sàn ở mọi điểm chuyển vật liệu/chênh cốt; chi tiết trần ở mọi bậc trần, hộp rèm, shadow line.
- [ ] Thứ tự vùng đúng; tag xếp cột, leader thẳng góc không cắt chữ; tên phòng đặt trước, dim tránh tên; ảnh, legend không đè hình; không thu nhỏ chữ để nhét vừa.
- [ ] Hạng mục chờ phối hợp ghi rõ; phần kiến trúc tag ARC; mọi tiền tố có trong legend; đã soát chính tả.
