# Mẫu hồ sơ căn hộ cải tạo (tham chiếu AMINH Apartment V14)

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 7b của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

Đọc file này khi lập hồ sơ căn hộ / nhà ở cải tạo nội thất.

## Cấu trúc hồ sơ
- Danh mục tờ có cột **Ngày sửa đổi hiện hành** cho từng tờ, lấy từ Sheet List Table của sheet set (file khung_ten_sheet_set.md).
- Thứ tự tờ đi từ tổng thể vào chi tiết: bìa, danh mục, legend & ghi chú chung → 3D bóc mái/view theo phòng → hiện trạng → phá dỡ, sửa chữa → điện (ổ cắm) → sơn → bố trí → trần đèn → lát sàn → mặt bằng nội thất + bảng mã → mặt cắt, mặt đứng phòng → mã thiết bị + bảng thiết bị → bảng vật liệu, artwork → chi tiết từng món → phụ lục phụ kiện.
- Mỗi món đồ gỗ một tờ (hoặc nhóm tờ .1/.2), tên tờ = tên món, khớp mã FF trên mặt bằng.

## Tờ 3D cho chủ đầu tư duyệt
- 3D ortho bóc mái theo từng phòng, leader ghi **công năng từng ngăn** (ngăn snack, đồ khô, giá bát, thùng rác…), để chủ đầu tư duyệt công năng trước kích thước.
- Mặt cắt dọc toàn căn có tô màu vật liệu, thể hiện quan hệ các phòng và tủ.

## Bố cục tờ chi tiết đồ gỗ
- Cùng một tờ: 3D ortho (+ ảnh render) · mặt bằng · mặt đứng chính · mặt bên · mặt sau · mặt cắt dọc/ngang/bằng · chi tiết 1:2–1:5 (rãnh LED, mép đá, nẹp, tay nắm) · **bảng Material Takeoff của món đó** (mã vật liệu, model, hãng, ảnh mẫu, ĐVT, khối lượng: m² / cái / md tùy hạng mục).
- Mặt bằng và mặt đứng có thể tô màu vật liệu thật để đọc nhanh mặt nào dùng vật liệu nào. Trong CAD dùng hatch mẫu hoặc màu nhạt; SOLID chỉ xám nhạt (SKILL.md mục 3.7).
- Callout dẫn sang chi tiết phóng to đặt ngay tại điểm cần xem. Chi tiết phóng to là viewport (MVIEW) nhìn vào hình gốc, không phải hình copy phóng to (SKILL.md mục 3.4).

## Ký hiệu trên mặt đứng tủ
- Hướng mở cánh: **đường chéo nét đứt**, đỉnh tam giác ở phía bản lề. Cánh lật thì đỉnh ở cạnh bản lề trên/dưới.
- Ngăn kéo: khung nét đứt có chữ "NGĂN KÉO".
- Thiết bị âm tủ (máy rửa bát, tủ lạnh, lò): vẽ nét đứt và ghi kích thước khoang chờ.
- Phần khuất, mặt sau: nét đứt (DASHED).

## Mặt bằng sửa chữa, phá dỡ
- Phần phá dỡ trên layer `DEMO`/`RENO_DEMO`, phần làm mới trên `RENO_NEW`.
- Ghi chú hạng mục tại vị trí: "Đổi cửa…", "Mua mới", "Thay thiết bị vệ sinh", "Điều chỉnh vị trí điều hòa, trát bù".
- Khối ghi chú quy trình chia **TRONG PHÒNG / NGOÀI PHÒNG** (vd chống thấm WC: màng cao 1.800, cổ ống 100 mm, chân cơ/bo góc, có lớp vữa bảo vệ trước khi lát).

## Mặt bằng ổ cắm, điện
- Nền nội thất vẽ nét đứt mờ để định vị theo đồ.
- Mỗi ổ cắm/đầu chờ dùng ký hiệu MEP của legend, ghi **công năng + cao độ từ sàn hoàn thiện** (vd "Ổ cắm đôi nồi cơm điện – H=1200").
- Dim định vị từ tường/trục, dùng EQ khi chia đều. Đầu chờ LED dùng ký hiệu riêng (layer `ELC_LEDS`).
- Mặt bằng đèn – công tắc: đánh số công tắc S1, S2… và nối dây (`ELC_WIRE`) theo mẫu "lighting & switch connection plan" của legend.

## Ốp lát
- Mặt đứng WC/bếp: vẽ lưới gạch, đánh dấu **viên khởi điểm** và mũi tên đánh số **thứ tự ốp** (có chú giải). Dim cao độ theo hàng gạch và thiết bị (gương, lavabo, vòi).
- Mặt bằng sàn: chỉ "tấm lát định vị", hatch theo hướng ván/gạch, ký hiệu điểm chuẩn và hướng lát của legend. Kèm bảng takeoff có ảnh mẫu trên cùng tờ.

## Quản lý sửa đổi và trách nhiệm
- **Đám mây sửa đổi** trên layer `REVN` (màu 10, có in) khoanh chỗ cần kiểm tra/đã sửa, kèm ghi chú khung.
- Ghi chú sửa đổi khung đỏ, chữ đỏ, mở đầu `YYMMDD –`.
- **Khung LƯU Ý đỏ** cho điều kiện phải xác nhận: kích thước thiết bị chủ đầu tư mua trước khi sản xuất tủ; mặt trong tủ lộ ra khi mở cánh phải cùng màu gỗ; danh mục đồ rời / chủng loại thiết bị chỉ mang tính tham khảo.

## Bảng thống kê phục vụ mua sắm, dự toán
- Bảng thiết bị: mã, số lượng, mô tả, kích thước, model, hãng, URL.
- Bảng vật liệu theo mã vật liệu: liệt kê từng món dùng vật liệu đó + khối lượng đúng đơn vị (ván/bề mặt theo m², phụ kiện theo cái, nẹp theo md), để bóc khối lượng.
- Danh mục đồ rời có ảnh để chủ đầu tư duyệt mua.
- Tag phòng: tên, số phòng, diện tích m².

## Checklist bổ sung trước khi giao
- [ ] Danh mục tờ cập nhật ngày sửa đổi.
- [ ] Có tờ legend & ghi chú chung lấy từ legend master, chỉ giữ ký hiệu có dùng trong hồ sơ.
- [ ] Mỗi tờ chi tiết đồ gỗ có đủ mặt nhìn + mặt cắt + chi tiết nút + bảng Material Takeoff.
- [ ] Mặt đứng tủ có ký hiệu hướng mở cánh, ngăn kéo, khoang thiết bị.
- [ ] Mọi ổ cắm có cao độ H và dim định vị.
- [ ] Mặt đứng ốp lát có viên khởi điểm và thứ tự ốp.
- [ ] Các điều kiện chủ đầu tư phải xác nhận đã nằm trong khung LƯU Ý.
- [ ] Xoá ghi chú nội bộ; giữ ghi chú sửa đổi có ngày.
