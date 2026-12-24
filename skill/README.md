# Tài liệu chi tiết – skill `ho-so-cad-trien-khai`

**Phiên bản tài liệu: v2 (2026-12-03)**. SKILL.md ghi cùng số phiên bản; khi sửa file ở đây thì tăng số phiên bản ở cả hai nơi.

Lịch sử phiên bản:
- v2 (2026-12-03): SKILL.md thêm chế độ Revit và đồng bộ CAD–Revit (mục 0, 3.14, phân loại kiểm tra ở mục 4); các quy định CAD giữ nguyên. Repo hiện chỉ có chuẩn CAD, chưa có template/family Revit.
- v1 (2026-11-28): bản đầu.

Skill tự tải repo này ở đầu mỗi lần lập/sửa hồ sơ. SKILL.md chứa quy trình và các quy định bắt buộc; các file dưới đây là phần chi tiết, chỉ đọc file liên quan đến việc đang làm.

| File | Nội dung | Đọc khi |
|---|---|---|
| `layer_net_in.md` | Bảng bút xtended.ctb, danh sách layer, kiểu nét, 5 nguyên nhân nét đứt in thành nét liền và cách xử lý | Thiết lập bản vẽ, gán layer/linetype, trước khi xuất PDF |
| `khung_ten_sheet_set.md` | Quy cách khung tên dọc K04, tờ bìa, đánh số tờ, ghi chú chung, sheet set, FIELD | Dựng layout, khung tên, danh mục tờ, sheet set |
| `tag_ky_hieu.md` | Đặt chú thích và leader, mũi tên, hệ tag theo legend master, ký hiệu tham chiếu, sàn/trần/MEP | Đặt tag, ghi chú, ký hiệu |
| `dim.md` | Quy định dim chung, 6 nguyên tắc, bảng dim theo loại tờ, kiểm tra "5 giây" | Dim bất kỳ tờ nào |
| `hatch.md` | Bảng hatch vật liệu mặt cắt, SOLID, PLINE, quy tắc nét vẽ | Vẽ mặt cắt, mặt đứng, chi tiết |
| `vat_lieu_thong_ke.md` | Hệ mã FIN / theo nhóm, khối tiêu đề vật liệu, bảng Material Takeoff, NCS/RAL, vùng biển | Đánh mã vật liệu, lập bảng thống kê |
| `mau_can_ho_cai_tao.md` | Mẫu hồ sơ căn hộ cải tạo (AMINH V14) | Hồ sơ căn hộ / nhà ở cải tạo |
| `mau_DD_nha_nhieu_tang.md` | Mẫu hồ sơ DD nội thất nhà nhiều tầng: đánh số, 10 mặt bằng chủ đề, đặt chú thích, gói WC, tờ đồ gỗ/cửa | Hồ sơ DD nội thất nhà nhiều tầng |

Thư mục khác:
- `CAD_Blocks_Library.dxf` / `CAD_Blocks_Library.dwg` (gốc repo): thư viện block trang thiết bị, đồ nội thất; chỉ dùng khi Tung đồng ý và đã duyệt từng block (SKILL.md mục 3.12).
- `scripts/lt_fix.py`: chuẩn hoá linetype (mẫu ISO mm, LTSCALE 0.3, PLINEGEN). `python3 -I lt_fix.py in.dxf out.dxf 0.3`
- `scripts/pdf_render.py`: xuất PDF xem trước bằng ezdxf, đã vá lỗi nét trong viewport, ẩn layer không in. `python3 -I pdf_render.py in.dxf out.pdf [layout ...]`
- `img/mui_ten_leader.png`, `img/ky_hieu_mat_cat.png`: hình chuẩn để đối chiếu.
- `img/xtended_logo.png`: logo xtended cho dải chân tờ K04, chỉ dùng khi Tung chọn đưa logo vào khung tên (`khung_ten_sheet_set.md` mục 1).

Quy tắc sửa tài liệu:
- Quy định áp dụng cho mọi hồ sơ: sửa trong SKILL.md (qua thẻ đề xuất). Chi tiết tra cứu: sửa file ở đây.
- Đổi tên, thêm hoặc xoá file trong thư mục này thì sửa luôn bảng trên và mục lục trong SKILL.md.
- Tài liệu và SKILL.md mâu thuẫn nhau: skill dừng lại hỏi Tung, không tự chọn.
