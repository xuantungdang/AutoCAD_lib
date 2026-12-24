# Khung tên, thông tin chung, sheet set

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 1 và 1c của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

## 1. Khung tên / thông tin chung
- **Khung tên mặc định: khung tên dọc theo mẫu K04** (hồ sơ chi tiết Kiosk K04 – Kiss Bazaar). Chỉ dùng khung tên trong file DXF master xtended (layout `a3 basic - horizontal/vertical`, block `SHEET A4 - BASIC`) khi Tung yêu cầu rõ. Không dùng các layout "concept"/g8 cũ (attribute tiếng Pháp).
- Quy cách khung tên dọc K04 (khổ A3 đứng 297 × 420, kích thước tính trên giấy từ mép giấy):
  - Khung viền nét mảnh cách mép giấy 6 mm cả 4 phía. Lề trong 12 mm: chữ và đường kẻ ngang chạy từ x = 12 đến x = 285.
  - **Dải đầu tờ (header)**: 4 cột chữ bắt đầu tại x = 12 / 82 / 152 / 222 (cách đều 70 mm), mỗi cột tối đa 3 dòng chữ in hoa ≈ 2,2 mm, khoảng dòng ≈ 3,6 mm, dòng đầu chân chữ ≈ 12 mm từ mép trên. Đường kẻ ngang mảnh tại y = 24 mm ngăn header với vùng vẽ. Không kẻ ô, không nhãn trường.
    - Cột 1: tên dự án (vd KIOSK K04 - KISS BAZAAR) / địa điểm (PHÚ QUỐC, VIỆT NAM).
    - Cột 2: bộ môn (KIẾN TRÚC, NỘI THẤT…) / số tờ (A002) / lần sửa đổi (REV 00).
    - Cột 3: tên tờ (DANH MỤC BẢN VẼ & GHI CHÚ CHUNG) / hạng mục (KIOSK K04 - BAKERY) / ngày sửa đổi hiện hành của tờ (dd/mm/yy).
    - Cột 4: giai đoạn (vd THIẾT KẾ CHI TIẾT ĐIỂN HÌNH) / NGÀY PHÁT HÀNH: dd/mm/yy / TỶ LỆ: 1:xx (ghi "-" khi tờ nhiều tỷ lệ hoặc không tỷ lệ; tỷ lệ từng hình ghi ở tên hình).
  - **Dải chân tờ (footer)** (Tung 25/12/2026): đường kẻ ngang mảnh tại y = 400 mm (cách mép dưới 20 mm). Bên phải: **số tờ cỡ lớn** (cao ≈ 6 mm), căn phải tại x = 285. Bên trái **không ghi chữ**: bỏ dòng "KÍCH THƯỚC GHI BẰNG mm, CAO ĐỘ GHI BẰNG m. KHÔNG ĐO TRÊN BẢN VẼ." (hồ sơ chuyên môn không ghi điều ai cũng hiểu; không chuyển câu này sang ghi chú chung) và bỏ dòng "TÊN DỰ ÁN | ĐỊA ĐIỂM" (trùng header).
    - **Có logo** (Tung chọn ở bước hỏi đầu, SKILL.md mục 1 bước 2): logo xtended `img/xtended_logo.png` đặt ở góc trái dải chân tờ, sát lề x = 12, trong dải giữa đường kẻ y = 400 và viền khung. Phần chữ logo cao ≈ 5 mm (rộng ≈ 29 mm), đáy chữ thẳng đáy số tờ cỡ lớn. PNG 320 × 132 px nền trong suốt, phần chữ chiếm ≈ 298 × 52 px (tính tỷ lệ theo phần chữ, không theo khung ảnh). CAD: IMAGE trên layer `TBLK`, IMAGEFRAME = 0, đường dẫn tương đối, gửi kèm PNG trong gói bàn giao. Revit: ảnh đặt trong family khung tên. Không tự vẽ lại logo.
    - **Không logo**: để trống góc trái, chỉ còn số tờ cỡ lớn.
  - Vùng vẽ nằm giữa y = 24 và y = 400, x = 12 đến 285. Viewport không được lấn ra ngoài vùng này.
  - Khung tên mặc định không có tên đơn vị, chữ ký; logo chỉ có khi Tung chọn (xem footer). Font theo SKILL.md mục 3.3.
  - Tờ bìa dùng cùng khung tên, nội dung: phối cảnh lớn + khối chữ góc dưới trái (HỒ SƠ / giai đoạn / tên công trình cỡ lớn / mô tả hạng mục / địa điểm / NGÀY PHÁT HÀNH / LẦN PHÁT HÀNH).
  - Đánh số tờ theo mẫu K04: A0xx tờ chung (A001 bìa, A002 danh mục & ghi chú chung), C1xx phối cảnh/3D, A1xx mặt bằng, A2xx mặt đứng, A3xx mặt cắt, A4xx chi tiết, A9xx bảng thống kê.
- Giai đoạn (DESIGNSTATUS): ghi đúng tên giai đoạn Tung yêu cầu (ví dụ "THIẾT KẾ CHI TIẾT ĐIỂN HÌNH"), không tự đặt "THIẾT KẾ THI CÔNG" hay giữ giá trị mẫu.
- Địa điểm phải ghi rõ (ví dụ "PHÚ QUỐC, VIỆT NAM"). Không để trống hay "........", "####".
- Không tự thêm tên đơn vị, địa chỉ, website, điện thoại, logo nào nếu Tung không cung cấp (logo xtended chỉ có khi Tung chọn đưa vào khung tên, hoặc khi dùng khung tên master). Không mượn branding từ file mẫu của bên khác.
- Đường gạch dưới giữa tên hình vẽ và tỷ lệ phải **dài đúng bằng text tên hình vẽ**. Nên dùng MTEXT có gạch chân (\L…\l) để khớp với mọi font.
- Chú giải ký hiệu tag chỉ ghi tên loại đối tượng (vd "Vật liệu", "Đồ rời", "Đèn chiếu sáng"). Không ghi mô tả hình dạng tag trên bản vẽ.
- Ghi chú chung không ghi "Hồ sơ lập từ mô hình 3D…", "kích thước đo trên mô hình". Mọi ghi chú, bảng, mô tả vật liệu không dùng cụm "… theo mô hình (3D)": hồ sơ triển khai ghi thông số như thông số thiết kế.
- Ghi chú chung dùng bộ GENERAL NOTES song ngữ của legend master (xem bản vẽ chi tiết & bảng vật liệu; FFL ±0.000 tính từ sàn hoàn thiện mỗi tầng; cao độ trần tính từ FFL ±0.000; ổ cắm, điều hòa, nắp thăm do tư vấn MEP xác nhận; cao độ ổ cắm WC xem chi tiết WC; dùng shadow line ở mép tường-trần; nhà thầu chịu trách nhiệm kết cấu, chống cháy, tiêu chuẩn kỹ thuật). Chỉ giữ dòng nào liên quan đến hồ sơ.
- Ảnh (phối cảnh, render, ảnh mẫu, ảnh đồ rời) không có khung bao: đặt IMAGEFRAME = 0 và khi xuất PDF không vẽ đường bao ảnh.

## 2. Thiết lập Sheet Set
- File CAD tạo ra **phải được thiết lập Sheet Set** (file .dst gửi kèm cùng thư mục DWG, đường dẫn tương đối). Mỗi tờ là một layout được đưa vào sheet set (Import Layout as Sheet). Không giao bộ layout rời không quản lý.
- **Sheet Number** và **Sheet Title** của từng tờ khớp danh mục tờ. Tên layout đặt theo dạng `SỐ TỜ - TÊN TỜ`.
- Chia **subset** theo nhóm tờ, sắp đúng thứ tự từ tổng thể vào chi tiết (file mau_can_ho_cai_tao.md).
- Thông tin chung khai báo ở **Sheet Set Properties** (tên dự án, giai đoạn, địa điểm, chủ đầu tư, ngày phát hành…). Thông tin riêng từng tờ (ngày sửa đổi hiện hành, người vẽ, kiểm tra…) khai báo bằng **custom property cấp sheet**.
- Các trường khung tên dùng **FIELD** liên kết thuộc tính sheet set/sheet, không gõ tay. Khung tên dọc K04: tên dự án, địa điểm, bộ môn, số tờ (cả ở header và số tờ cỡ lớn ở footer), REV, tên tờ, hạng mục, ngày sửa đổi, giai đoạn, ngày phát hành, tỷ lệ. Khung tên master (khi được yêu cầu): các attribute PROJECT, ADDRESS, CLIENTNAME, DESIGNSTATUS, DWGNO, ISSUEDATE, RDATE… Sửa một chỗ thì toàn bộ tờ cập nhật.
- **Danh mục tờ** trên tờ bìa tạo bằng **Sheet List Table** từ sheet set (có cột ngày sửa đổi hiện hành), cập nhật tự động.
- Tên hình, callout chi tiết, ký hiệu mặt cắt dùng view label/callout block của sheet set (số hình – số tờ là FIELD), để khi đổi số tờ thì tham chiếu tự cập nhật.
- Khai báo sheet template (DWT) và page setup override (khổ giấy, `DWG To PDF.pc3`, `xtended.ctb`). Xuất PDF cả bộ bằng **Publish từ sheet set**, đúng thứ tự tờ.
- Nếu công cụ/script không tạo được file .dst trực tiếp, phải báo Tung trước. Tối thiểu: đặt tên layout chuẩn, khung tên có sẵn chỗ cho FIELD, và gửi kèm hướng dẫn hoặc script (.scr/LISP) để dựng sheet set trong AutoCAD.
