# Bảng thống kê và mã vật liệu

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 6 của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

- Chữ dài phải xuống dòng trong ô; chiều cao hàng tự giãn theo số dòng. Không để chữ tràn sang ô bên cạnh.
- Ảnh mẫu vật liệu (texture) phải nằm gọn, căn giữa trong ô "Mẫu". Khai báo đúng kích thước pixel thật của ảnh khi chèn IMAGE vào DXF. Ảnh trong danh mục đồ rời cũng ẩn nét bao.
- Tiêu đề chính của bảng thống kê (tên bảng và hàng tiêu đề cột) để **Bold** (bản Bold của font đã chọn).
- **Xác định hệ mã vật liệu trước khi đánh mã.** Mỗi hồ sơ chỉ dùng một hệ, không trộn hai hệ trong cùng hồ sơ/dự án:
  - **Hồ sơ kiến trúc, công trình có nhiều vật liệu → tiền tố chung `FIN-xxx`.** Mọi vật liệu hoàn thiện dùng chung tiền tố FIN. Ưu điểm: dễ kiểm soát danh mục tổng, không trùng lặp hay tranh cãi về cách viết tắt. Nhược điểm: nhìn mã trên bản vẽ không biết ngay là đá, gỗ hay sơn, phải tra Legend / Material Schedule.
  - **Hồ sơ nội thất → tiền tố theo nhóm vật liệu** (phổ biến nhất với tư vấn ID). Tiền tố thể hiện bản chất vật liệu, đọc mã là biết loại.
  - Chưa rõ hồ sơ thuộc loại nào (vd kiến trúc nhỏ kèm nội thất, kiosk) thì hỏi Tung trước khi đánh mã. Ghi hệ đã chọn vào legend và tiêu đề bảng vật liệu.
- **Hệ FIN (kiến trúc)**: dải số theo nhóm của xtended, biến thể thêm chữ cái (vd FIN-151a, FIN-151b):
  - FIN-001~050: Gạch (đất nung, ceramic, granite nhân tạo, mosaic)
  - FIN-051~100: Đá (granite, marble, sa thạch, đá phiến, sỏi, solid surface)
  - FIN-101~150: Gỗ & tấm phủ (gỗ tự nhiên, veneer, laminate, acrylic, nhựa, melamine)
  - FIN-151~200: Sơn (sơn nước, sơn dầu, sơn bê tông, sơn xi măng, epoxy)
  - FIN-201~250: Kim loại (inox, nhôm, thép, đồng, đồng thau, đồng thiếc)
  - FIN-251~300: Kính, gương (dán, cường lực, trong, phun cát, mờ, gương)
  - FIN-301~…: Vật liệu đặc biệt (thảm, tre, mây, gạch kính, decal…)
- **Hệ theo nhóm vật liệu (nội thất)**, dạng `TIỀN TỐ-số`:
  - ST-01: Stone – Đá
  - WD-01: Wood – Gỗ
  - PT-01: Paint – Sơn
  - MTL-01: Metal – Kim loại
  - TL-01 hoặc CT-01: Tile – Gạch (chọn một trong hai cho cả dự án)
  - WC-01: Wallcovering – Giấy dán tường
  - GL-01: Glass – Kính
  - Vật liệu ngoài các nhóm trên: đặt tiền tố mới cùng nguyên tắc (viết tắt tiếng Anh của bản chất vật liệu), khai báo trong legend trước khi dùng và báo Tung.
- Cả hai hệ đều dùng thêm COL-01~… (màu tham chiếu) và GP-01~… (graphic), và cùng dùng block tag `DA-FNSH-INDICATOR`.
- Trước bảng Material Takeoff (cùng tờ) luôn có khối tiêu đề in đậm 2 dòng "INTERIOR FINISHES SPECIFICATIONS" / "DANH MỤC VẬT LIỆU HOÀN THIỆN", tiếp theo là danh mục mã song ngữ của hệ đang dùng:
  - Hệ FIN: `FIN-001~050 : Tile / Gạch` · FIN-051~100 Stone / Đá · FIN-101~150 Wood / Gỗ · FIN-151~200 Paint / Sơn · FIN-201~250 Metal / Kim loại · FIN-251~300 Glass / Kính, gương · FIN-301~ Special Material / Vật liệu đặc biệt · COL Reference Color / Màu tham chiếu · GP Graphic / Đồ họa.
  - Hệ theo nhóm: `ST : Stone / Đá` · WD Wood / Gỗ · PT Paint / Sơn · MTL Metal / Kim loại · TL (hoặc CT) Tile / Gạch · WC Wallcovering / Giấy dán tường · GL Glass / Kính · COL Reference Color / Màu tham chiếu · GP Graphic / Đồ họa. Chỉ liệt kê tiền tố có dùng trong hồ sơ.
- Mã màu sơn dùng **hệ NCS** (vd NCS S 0500-N). Phân biệt rõ sơn NGOẠI THẤT và NỘI THẤT trong mô tả. Mặt ngoài trời (kể cả mặt trong của kiosk hở) dùng sơn ngoại thất. Chỉ khi không có mã ngoại thất phù hợp mới đề xuất mã màu nội thất, kèm ghi chú yêu cầu nhà cung cấp pha màu sơn ngoại thất tương đương.
- Màu kim loại ghi mã RAL.
- Bảng Material Takeoff có cột **ĐVT** riêng và cột **KHỐI LƯỢNG (THAM KHẢO)**. Không phải cái gì cũng tính theo diện tích. Chọn đơn vị theo bản chất từng hạng mục: bề mặt hoàn thiện (sơn, đá, sàn, kính, ngói, laminate) tính m². Phụ kiện, chi tiết rời (tay nắm, bản lề, khóa, tay chống hơi, chân tăng chỉnh) tính **cái/bộ**. Nẹp, chỉ, phào, LED dây tính **md**. Không bao giờ để khối lượng 0,0 m² cho chi tiết nhỏ. Ghi chú bảng: "Khối lượng mang tính tham khảo, chưa tính hao hụt; nhà thầu bóc lại theo thực tế".
- Công trình vùng biển (môi trường ăn mòn cao): spec ghi rõ kim loại lộ thiên phải sơn kháng muối (thép mạ kẽm nhúng nóng + sơn tĩnh điện kháng muối). Dùng inox thì bắt buộc **Inox 316 (SUS 316)**. Áp dụng cả cho đồ rời, đèn, phụ kiện, biển hiệu, và ghi thêm vào ghi chú chung.
- Hạng mục hiện hữu (ví dụ "Gờ lan can hiện hữu") ghi là hiện hữu, không bóc khối lượng như hạng mục làm mới.
- Cột mã phải đủ rộng cho mã dài nhất (vd FIN-151a, MTL-01a, FF01.2). Không để mã bị ngắt dòng giữa chừng.
- Mỗi tiền tố tag phải có đúng một bảng gốc. Không có tag nào thiếu bảng tra (vd tag LIT mà không có bảng đèn).
