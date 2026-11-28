# Kích thước (dim)

> Tài liệu chi tiết của skill `ho-so-cad-trien-khai` (phiên bản xem `skill/README.md`). Chuyển nguyên văn từ mục 3 và 3b của SKILL.md cũ. Quy định bắt buộc chung nằm trong SKILL.md; khi tài liệu này và SKILL.md mâu thuẫn thì dừng lại hỏi Tung.

## 1. Quy định chung
- Dùng dimstyle `cot_ANNO` (và các biến thể _a/_b/_ab) trên layer `DIM_ANNO`, annotative, đơn vị mm (SKILL.md mục 3.3).
- **Mọi nhóm dim có 3 lớp**: (1) chuỗi chi tiết, (2) tổng theo nhóm/độ dày cấu tạo, (3) tổng toàn bộ.
- Dim đặt cách hình vẽ ≥ 8 mm (giấy), các lớp cách nhau ~7 mm. Không "dính" vào hình vẽ.
- Dim nhỏ làm số chồng nhau: đưa số của đoạn ngoài cùng ra ngoài đường gióng; các đoạn nhỏ ở giữa thì so le trên/dưới đường dim. Đường gióng trùng nét hình thì dùng biến thể _a/_b/_ab.
- Vòng tròn ký hiệu trục phải nằm **ngoài toàn bộ lưới dim**.
- Không dim kích thước từng tấm ốp (Smartboard, tấm trần…). Chỉ dim cấu kiện, khoảng mở, cao độ, độ dày cấu tạo.
- Mặt cắt chi tiết: phải có dim cao độ từ **mặt nền/đường** lên các lớp chính (ví dụ lên mặt lớp lót cemboard), độ dày lớp hoàn thiện (đá…), và dim phía trong (từ sàn hoàn thiện lên mặt bàn).
- Không dim vào chi tiết không hiển thị trên bản vẽ đó (bị khuất, bị cắt bỏ, nằm ngoài vùng vẽ). Ngoại lệ duy nhất: dim vào trục/tâm để lấy EQ. Cao độ cũng chỉ ghi tại nét có trên hình. Kiểm tra tự động: mỗi điểm dim phải trùng một nét thấy được (hoặc là trục).

## 2. Thủ pháp dim: dim chỗ nào, bỏ chỗ nào
Mục tiêu: **ít dim hơn nhưng không thiếu số quan trọng**. Dim rối thường do dim sai tờ, dim từ mốc không thi công được, hoặc lặp số đã có. Số quan trọng "không thấy" là do bị vùi giữa chuỗi số nhỏ hoặc nằm ở tờ khác.

**Sáu nguyên tắc gốc**
1. Mỗi dim trả lời câu hỏi của một người thợ trên chính tờ đó. Không nói được "ai dùng số này, để làm gì" thì bỏ.
2. Dim từ mốc thi công được: trục, mặt tường hoàn thiện, tâm thiết bị, mép khoảng mở, FFL/CL. Không dim từ đường hatch, mép viên gạch, hoa văn, đường cong trang trí, đồ rời.
3. Một kích thước ghi một lần trong cả bộ, ở tờ chuyên đề của nó; tờ khác cần thì callout tham chiếu. Ngoại lệ: trục–trục và tổng được lặp trên mọi mặt bằng, mặt đứng để định vị.
4. Số quan trọng nằm chỗ dễ thấy nhất: lớp sát hình hoặc trên trục đối xứng. Thứ tự từ trong ra: chuỗi định vị (tâm, khoảng tới tường) → cấu kiện → tổng.
5. Chuỗi kín chừa một đoạn thả khi hiện trạng có sai số: ghi "CHECK ON SITE / KIỂM TRA HIỆN TRƯỜNG" hoặc "±" ở đoạn ít quan trọng nhất. Chuỗi chi tiết phải cộng đúng tổng.
6. Chiều cao tuyệt đối dùng ký hiệu cao độ (FFL, CL, tên tầng + FFL). Dim đứng chỉ cho kích thước tương đối trong một tầng.

**Bảng dim theo loại tờ**

| Tờ | PHẢI dim | KHÔNG dim | Thủ pháp đặt |
|---|---|---|---|
| Mặt bằng kích thước & cửa | Trục–trục + tổng · thông thủy mỗi phòng 2 chiều · vị trí vách mới so với trục/tường · vị trí, bề rộng khoảng mở cửa · hộp kỹ thuật, trụ | Đồ đạc · gạch · trần · đèn · phần thuộc kiến trúc (chỉ tag ARC) | Dim thông thủy trong phòng, sát tường, gióng từ mặt hoàn thiện; trục và tổng ngoài cùng |
| Mặt bằng lát sàn | Kích thước vùng lát đặc biệt (thảm đá, viền) + khoảng tới tường/trục · điểm chuẩn lát · chênh cốt · dốc | Từng viên gạch chuẩn (khổ gạch ghi ở bảng vật liệu + điểm chuẩn + hướng lát) · vùng lát thường chạy hết phòng | Dim chạy qua trục đối xứng vùng lát, một chuỗi gồm khoảng tới tường + viền + vùng |
| Mặt bằng cao độ trần | Bề rộng từng bậc trần theo chuỗi qua tâm phòng + khoảng tới tường · kích thước khoang trần · cao độ bằng tag CL | Bậc chênh nhỏ (50) bằng dim: dùng ký hiệu bậc + số · cao độ bằng dim đứng | Một chuỗi ngang + một chuỗi dọc qua tâm phòng |
| Mặt bằng định vị đèn | Tâm đèn tới mép trần/tường gần nhất · khoảng giữa các đèn · tâm đèn chùm tới trục bàn/phòng · chiều dài LED dây | Dim đèn trên tờ nối dây công tắc · đèn trang trí gắn đồ/tường (định vị ở mặt đứng, tờ đồ gỗ) | Đường dim đi trùng hàng đèn (qua tâm các đèn); đối xứng ghi từ tâm ra; chia đều dùng EQ |
| Mặt bằng ổ cắm | Cao độ H mỗi ổ (ghi chữ, không dim đứng) · vị trí ngang so với tường/đồ đóng | Dim lên đồ rời | Nhóm ổ ghi một H chung; dim từ góc tường gần nhất |
| Mặt đứng phòng | CL · chuỗi đứng theo cấu tạo ốp (len, gờ, pano, phào) · chuỗi ngang theo khoảng mở, pano, tới trục · tổng trục · dim cục bộ cao gương, đèn tường, ổ cắm, tay nắm khi cần | Kích thước cửa (thuộc tờ cửa, chỉ tag D) · cửa sổ ARC · đồ rời · hoa văn, tranh, giấy dán tường | Offset lặp (khung phào cách 120) dim một lần + "TYP.", không lặp ở mọi pano |
| Gói WC 1/25 | Tâm từng thiết bị (lavabo, bồn cầu, sen, phễu) tới tường hoàn thiện · khoảng trống sử dụng trước thiết bị · hộp gen · chia gạch từ điểm chuẩn · cao lavabo, gương, vòi, sen ở mặt đứng | Hình dạng thiết bị (tag SAN) · từng viên gạch | Lớp dim trong cùng là lớp định vị tâm thiết bị |
| Cầu thang | Trục · bề rộng vế, chiếu nghỉ, tổng chiều dài vế · cao độ tầng · tầng–tầng · trần + khoảng kỹ thuật · cao tay vịn | Từng bậc: đánh số bậc 01…n và ghi một lần "n bậc × cao = tổng" | Mặt cắt: cột ngoài tầng–tầng, cột trong trần/kỹ thuật; bên kia là chuỗi ốp tường |
| Đồ gỗ (FF) | W/D/H tổng (cả ở dải dữ liệu) · chuỗi khoang (cánh, ngăn, thiết bị âm) · khoang chờ thiết bị · dày mặt đá · chân tủ · cao mặt bếp · tâm chậu, bếp ở top view | Phào, tay nắm (dùng ảnh + mã) · cấu tạo trong trên mặt đứng (để mặt cắt) | Dim đứng từng khoang sát mép khoang, tổng ngoài cùng; dim ngang chuỗi dưới chân tủ |
| Cửa | Thông thủy cánh + tổng khuôn (top view) · cao cánh · cao tay nắm · chia pano · bản khuôn | Phụ kiện (ma trận ảnh – mã) | Chia pano một bên, cao tay nắm bên kia |
| Chi tiết 1/5, 1/10 | Dày lớp có ý nghĩa thi công · chênh cốt · bề rộng ngưỡng · khe, shadow line · cao độ CL các bậc | Lại vị trí đã có ở mặt bằng | Lớp cấu tạo ghi chữ dạng lược, chỉ dim lớp thợ phải kiểm |

**Thủ pháp để dim không rối**
- Một đường dim làm hai việc: đặt trên trục đối xứng hoặc trên hàng thiết bị, vừa cho số vừa cho thấy thẳng hàng/đối xứng.
- EQ cho chia đều, TYP. cho lặp lại; không ghi cùng một số nhiều lần.
- Gom dim lẻ vào một chuỗi; mỗi hướng một chuỗi.
- Mỗi cạnh tối đa 3 lớp (SKILL.md mục 3.8). Cần lớp thứ 4 là dim sai tờ: tách sang tờ chuyên đề hoặc hình phóng to.
- Dịch dim, không dịch chữ: tên phòng, tag, ký hiệu đặt trước, số dim tránh chúng.
- Số dim không đặt trên hatch dày hay ký hiệu thiết bị; trùng tâm đối tượng (vd tâm đèn chùm) thì đẩy số lệch tâm.
- Đoạn quá ngắn: đưa số ra ngoài gióng hoặc so le; không thu nhỏ chữ.
- Không dim kép cùng một số ở hai tờ khác tỷ lệ: tờ 1/75 ghi tổng phòng, chi tiết để gói 1/25.

**Kiểm tra "5 giây"**: với mỗi tờ, hỏi câu của người thợ dùng tờ đó; không tìm ra số trong khoảng 5 giây nghĩa là số đó thiếu, bị vùi hoặc nằm sai tờ.
- Kích thước & cửa: tường mới cách trục bao nhiêu, phòng thông thủy bao nhiêu, cửa ở đâu rộng bao nhiêu?
- Lát sàn: bắt đầu lát từ đâu, vùng đá/thảm đặc biệt ở đâu, kích thước?
- Trần: trần cao bao nhiêu, mỗi bậc rộng bao nhiêu?
- Định vị đèn: đèn cách tường/mép trần bao nhiêu, đèn chùm nằm ở tâm cái gì?
- Ổ cắm: cao bao nhiêu, cách góc tường bao nhiêu?
- Mặt đứng: phào, pano cao bao nhiêu, đèn tường, gương ở cao độ nào?
- WC: tâm bồn cầu, lavabo, phễu ở đâu, lavabo cao bao nhiêu?
- Thang: bao nhiêu bậc, cao bậc, cao tầng, cao tay vịn?
- Đồ gỗ: tủ to bao nhiêu, khoang thiết bị bao nhiêu, mặt bếp cao bao nhiêu?
- Cửa: lọt lòng bao nhiêu, tay nắm cao bao nhiêu?
