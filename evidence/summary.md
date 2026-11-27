# Tổng hợp bằng chứng pain

> Guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Giả thuyết: `evidence/hypothesis.md` (giả thuyết 1 — trợ giảng dưới video; giả thuyết 2 — sai câu ôn tập cuối ngày).

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ | `evidence/data-mining.md` · script `evidence/count.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☑ 3 người (qua tin nhắn) | `evidence/interviews/P1.md`, `P2.md`, `P3.md` · bộ câu hỏi `cau-hoi.md` |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | — không làm | — |

## 2. Số chính

- **Đào data** (`data/preclass`, 05–25/11/2026, chi tiết `evidence/data-mining.md`):
  - 399/1968 (20,3%) lượt ôn tập cuối ngày sai ngay lần đầu · 69/77 (89,6%) học viên làm ôn tập sai ≥1 câu · trung bình 8,7 lượt sai / học viên có sai / tháng.
  - 1970/1970 lượt ôn tập hiện đáp án / lời giải ngay; 0/399 lượt sai được làm lại.
  - Sau câu sai, chỉ 49/399 (12,3%) mở lại video của chính bài đó trong 15 phút — không khác sau câu đúng (215/1569 = 13,7%).
  - 10/83 (12,0%) câu có ≥10 lượt bị sai ≥40%.
  - Quy mô: 77/436 (17,7%) học viên có hoạt động có làm ôn tập.
- **Phỏng vấn** (3 học viên L3 ngoài nhóm, có làm ôn tập; ngưỡng ở `evidence/hypothesis.md` giả thuyết 2): **1/3 người gặp đúng pain** (P1) · 1/3 một phần (P2: đã rõ mình sai ở đâu, có tự tìm lại slide) · 1/3 có pain nhưng khác nguyên nhân (P3: làm vội, không đọc lời giải) · số lần / tháng: P1 3–4, P2 2, P3 không nhớ (tự ước "trên chục") · mỗi lần tìm lại đoạn giảng: P2 2–3 phút (P1, P3 không tìm) · **3/3 không xem lại video** · **0/3 thấy "Hỏi Snoop" giúp được** (P1 bỏ vì "chung chung", P2 bỏ vì "vòng vo", P3 không biết nút ở đâu)

| | Vai | Gặp pain? | Số lần / 1 tháng qua | Lần gần nhất mất | Đang xoay xở bằng |
|---|---|---|---|---|---|
| P1 | học viên L3B, làm ôn tập đều 2 tuần qua | Có (đọc lời giải "vẫn hơi lơ mơ", không quay lại video) | 3–4 | không quay lại video (ngại tua tìm đoạn) | ChatGPT (chụp màn hình câu hỏi) |
| P2 | học viên L3B, làm ôn tập đủ 2 tuần qua | Một phần (đã rõ mình sai ở đâu; có tự tìm lại slide nhưng không thêm được gì) | 2 | 2–3 phút tìm trong slide (Ctrl+F) | ghi chú Notion + hỏi Discord lớp; đã thử Snoop rồi bỏ |
| P3 | học viên L3B, làm ôn tập 3–4 buổi / 2 tuần, thường làm vội | Có pain nhưng khác nguyên nhân (không đọc lời giải, "khoanh bừa"; không quay lại video) | không nhớ (tự ước "trên chục lần") | ~1 giây nhìn đáp án, không xem lại | hỏi bạn cùng bàn tóm tắt 30 giây |

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, bỏ tên)

Ví dụ từ data (mã dòng `answers.csv`, đã ẩn danh — lượt sai lần đầu ở câu khó, đã thấy đáp án, không mở lại video của bài trong 15 phút):
1. `A00515` · câu `d04-on-cot-hai` (sai 11/27 lượt) · 09/11 — data dòng `A00515`
2. `A00653` · câu `d03-on-tong-5-diem` (sai 12/20 lượt) · 10/11 — data dòng `A00653`
3. `A03563` · câu `d03-on-tong-5-diem` · 10/11 — data dòng `A03563`
4. Câu `d05-on-cot-canvas`: 12/15 lượt lần đầu sai, **cả 12 lượt sai đều chọn A** — `events.csv` `answer_submitted`, trường `chosen`
5. Trợ lý Snoop sau câu sai (thử 27/11, ảnh `evidence/screenshots/snoop.png`): giải thích lại lời giải chung, không có mốc giây hay câu trích từ bài

Trích lời người được phỏng vấn *(điền nguyên văn từ `P1.md`…, bỏ tên)*:
6. "nghĩ đến cảnh phải mở lại video dài mấy chục phút rồi tua đi tua lại tìm đúng cái đoạn 30 giây giảng ý đó thấy ngại quá, nên tôi tặc lưỡi bỏ qua luôn." — P1
7. "biết là mình đọc thiếu chữ nên sai, nhưng cái gốc vì sao bản chất nó lại thế thì vẫn hơi lơ mơ." — P1
8. "mất tầm 2-3 phút lướt qua mấy trang liên quan, nhưng slide ghi khá tóm tắt nên cũng không giải thích thêm được nhiều hơn phần lời giải." — P2
9. "nhiều lúc mình chọn sai không phải do không biết, mà do mình đang áp nhầm tư duy của bài toán khác sang." — P2
10. "Thấy hiện màu đỏ là tôi lướt mắt qua đúng 1 giây xem đáp án đúng là A, B, C hay D rồi bấm Next luôn cho kịp giờ nộp bài trước khi bước vào cửa lớp." — P3
11. "Quên sạch sành sanh luôn. Lên lớp ngồi nghe giảng như kiến thức mới tinh từ đầu." — P3

## 4. Các nguồn có khớp nhau không

Data nói: học viên sai 1/5 câu ôn tập, đã thấy đáp án, và sau đó gần như không quay lại video của bài (12,3%). Người dùng nói: **cả 3 không xem lại video** sau câu sai — **khớp** với data — nhưng **vì 3 lý do khác nhau**:
- P1: ngại mở video dài rồi "tua đi tua lại tìm đúng cái đoạn 30 giây" → đúng chỗ đau lát cắt nhắm tới.
- P2: đã hiểu mình sai ở đâu; có tìm lại nhưng trong **slide** (Ctrl+F, 2–3 phút), và cái còn thiếu là "khi nào lựa chọn của mình mới đúng".
- P3: làm vội, "khoanh bừa", không đọc lời giải, không để ý nút hỏi → trợ lý sau câu sai **không với tới** kiểu người dùng này.

**Lệch:** data không phân biệt được ba lý do này — "không quay lại video" có thể là không tìm được đoạn (P1), không cần (P2) hoặc không quan tâm (P3). Data cũng cho thấy 42/77 (54,5%) học viên chỉ làm ôn tập 1 ngày (Đ11) → kiểu P3 có thể không hiếm. Khảo sát (≥20 người, `evidence/survey/`) dùng để đếm tỉ lệ ba kiểu này.

## 5. Kết luận

- **Giả thuyết 1** (trợ giảng dưới video trả lời thiếu căn cứ): **đạt một vế, nhóm đổi hướng** — vế "không có mốc trích dẫn" đạt ngưỡng ≥10% (231/604 = 38,2% câu trả lời từ 13/11), vế thiếu ngữ cảnh không đạt (101/1245 = 8,1%). Đổi hướng vì trợ giảng đã có tính năng trích mốc (373/604 = 61,8%), "không có mốc" không đồng nghĩa thiếu căn cứ, và phần ôn tập cuối ngày có chỗ đau lớn hơn.
- **Giả thuyết 2** (sai câu ôn tập cuối ngày, không được chỉ về đúng đoạn giảng): **chưa xác nhận — phải thu hẹp người dùng.** Data ủng hộ phần hành vi (20,3% sai lần đầu, 12,3% quay lại video bài). Phỏng vấn: **1/3 người** gặp đúng pain theo ngưỡng (cần ≥2/3) → **không đạt ngưỡng "đúng"**; cũng không đạt ngưỡng "sai" (không ai trong 3 người nói đọc lời giải là đủ hiểu hoàn toàn: P2 "hiểu khoảng 85%"). Pain có thật ở cả 3 (3/3 không xem lại video, 2/3 quên hoặc chỉ hiểu khi lên lớp), nhưng **chỉ kiểu P1** (có đọc lời giải, muốn xem lại nhưng ngại tìm đoạn) là người lát cắt giúp được.
- **Hệ quả cho lát cắt:** người dùng chính nên thu hẹp thành *học viên có đọc lời giải sau câu sai nhưng không tìm lại đoạn giảng* (kiểu P1); kiểu P3 (làm vội) nằm ngoài lát cắt. Phần "giải thích vì sao lựa chọn của mình sai" quan trọng ngang mốc giây (P1, P2 đều thiếu phần "gốc / khi nào mới đúng").
- **Điều vẫn chưa biết:** tỉ lệ ba kiểu P1 / P2 / P3 trong khoá (chờ khảo sát); số phút mỗi lần tìm lại đoạn giảng (mới có 1 người: 2–3 phút).

## Lịch hẹn (dùng cho CP2 — chỉ ghi vai và giờ, không tên)

| Vai | Giờ hẹn | Đã xong? |
|---|---|---|
| | | |
