# Hatch và quy tắc nét vẽ

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 4 của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

## 1. Hatch vật liệu mặt cắt
- Hatch vật liệu mặt cắt theo chuẩn xtended (layer `*_H`, màu 8). Chỉnh tỷ lệ pattern để mật độ trên giấy giống mẫu trong file chuẩn:

| Vật liệu | Pattern |
|---|---|
| Gạch đất nung | ANSI31, 0° |
| Gạch chịu lửa | ANSI31, 0°, mau hơn |
| Gạch silicat / xi măng đặc | ANSI31, 90° |
| Gạch block bê tông | ANSI32, 90° |
| Bê tông cốt thép | BETONGAA (pattern riêng, gửi kèm file .pat) |
| Bê tông đúc sẵn | ANSI37, 45° |
| Vữa, thạch cao trát | AR-CONC |
| Ván dăm, tấm gỗ công nghiệp | ANSI34 |
| Kim loại (mặt cắt) | SOLID xám nhạt ACI 253 |
| Vật liệu cách nhiệt/hút âm | ANSI31, 45°, thưa (kèm nét BATTING) |
| Chống thấm, màng chống hơi | thể hiện bằng nét (DASHDOT cho màng chống hơi) |
| Matit, keo | AR-SAND |
| Kính | ANSI31, 315°, mau |
| Vật liệu tổng hợp | SOLID xám nhạt ACI 254 |
| Đá tự nhiên | ANSI32 |


## 2. SOLID, PLINE và các quy tắc nét vẽ khác
- **SOLID chỉ được dùng màu xám nhạt** (ACI 253, 254 hoặc RGB ≥ 153). **Cấm SOLID đen hoặc xám đậm** (ACI 7, 250, 251, 252, ByLayer màu đen…), kể cả trong tam giác cao độ. **Ngoại lệ được tô SOLID đen** (chỉ các vị trí này):
  - Đầu mũi tên: hai ngạnh tô đặc trong block `User-R-Angle-1` / `DA-START POINT` của legend master (leader tag, ghi chú, SLOPE, điểm chuẩn lát).
  - Ký hiệu mặt cắt và mặt đứng `DA-SECT-ELEV-REF`: phần tô tam giác hướng nhìn, phủ kín sát viền (file tag_ky_hieu.md).
  - Block master khác còn phần tô đậm ngoài các vị trí trên thì đổi sang xám nhạt 254 khi dùng.
- Đồ nội thất trên mặt bằng tô SOLID xám nhạt (≈ RGB 179 hoặc ACI 253/254), layer riêng `FURT_H`, nằm dưới nét vẽ.
- Vật thể hình cầu, hình trụ, vòm cong (ống nước, đèn, chân ghế, chóp mái, phào vòm…) chỉ thể hiện đường bao/silhouette, không vẽ các nét phân đoạn (segment) của lưới tam giác bên trong.
- **Ưu tiên PLINE, hạn chế LINE**: các đoạn nối liền nhau thuộc cùng một đối tượng (đường bao cấu kiện, tiết diện thép, viền tấm, đường mặt đất, nét cắt, đường trục gãy, khung tag, đường biên vùng hatch…) vẽ bằng một LWPOLYLINE liên tục, đóng kín (closed) khi là đường bao khép kín. Không tách thành nhiều LINE rời nối đầu mút. LINE chỉ dùng cho nét đơn độc lập. Khi xuất nét từ mô hình 3D, nối các đoạn trùng đầu mút, cùng layer, cùng đối tượng thành pline (tương đương JOIN/PEDIT) trước khi giao.
- Tại vị trí giao giữa 2 khối (khối xuyên/chạm vào nhau) mà mô hình không có nét giao thì phải bổ sung nét giao.
- Mặt đứng có tường chính với ô cửa thoáng: các thành phần nhìn xuyên qua ô cửa (đồ nội thất trong nhà, ô cửa và chi tiết thuộc mặt tường phía sau…) vẽ nét xám (màu 250–255 in xám theo xtended.ctb) để không lẫn với đối tượng chính cần triển khai. Nét nhìn thấy phía sau thông thường dùng layer `_V`.
- Mặt đứng ốp lát (WC, bếp): **viên gạch khởi điểm hatch chéo** kèm ký hiệu điểm chuẩn lát đỏ của legend, mũi tên đánh số chỉ thứ tự ốp đi ra từ viên khởi điểm, có chú giải "THỨ TỰ ỐP" trên tờ.
- Thể hiện nét mặt đất/ mặt đường (nét đậm + gạch đất, layer `GRD_*`) ở mặt đứng, mặt cắt và chi tiết.
- Ký hiệu mặt cắt: dùng block `DA-SECT-ELEV-REF`; đường cắt CENTER mảnh, đoạn đầu đậm. Nét cắt không xuyên qua chữ.
