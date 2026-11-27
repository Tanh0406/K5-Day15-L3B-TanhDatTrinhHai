# Tổng hợp bằng chứng pain

> Guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Giả thuyết: `evidence/hypothesis.md` (giả thuyết 1 — trợ giảng dưới video; giả thuyết 2 — sai câu ôn tập cuối ngày).

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ | `evidence/data-mining.md` · script `evidence/count.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ đang làm | `evidence/interviews/P1.md`… |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | — không làm | — |

## 2. Số chính

- **Đào data** (`data/preclass`, 05–25/11/2026, chi tiết `evidence/data-mining.md`):
  - 399/1968 (20,3%) lượt ôn tập cuối ngày sai ngay lần đầu · 69/77 (89,6%) học viên làm ôn tập sai ≥1 câu · trung bình 8,7 lượt sai / học viên có sai / tháng.
  - 1970/1970 lượt ôn tập hiện đáp án / lời giải ngay; 0/399 lượt sai được làm lại.
  - Sau câu sai, chỉ 49/399 (12,3%) mở lại video của chính bài đó trong 15 phút — không khác sau câu đúng (215/1569 = 13,7%).
  - 10/83 (12,0%) câu có ≥10 lượt bị sai ≥40%.
  - Quy mô: 77/436 (17,7%) học viên có hoạt động có làm ôn tập.
- **Phỏng vấn:** __/__ người gặp pain *(n nhỏ không ghi %)* · số lần / tháng: P1 __, P2 __, P3 __ · mỗi lần mất __–__ phút

| | Vai | Gặp pain? | Số lần / 1 tháng qua | Lần gần nhất mất | Đang xoay xở bằng |
|---|---|---|---|---|---|
| P1 | học viên L3, làm ôn tập đều 2 tuần qua | Có (đọc lời giải "vẫn hơi lơ mơ", không quay lại video) | 3–4 | không quay lại video (ngại tua tìm đoạn) | ChatGPT (chụp màn hình câu hỏi) |
| P2 | học viên L3, làm ôn tập đủ 2 tuần qua | Một phần (đã rõ mình sai ở đâu; có tự tìm lại slide nhưng không thêm được gì) | 2 | 2–3 phút tìm trong slide (Ctrl+F) | ghi chú Notion + hỏi Discord lớp; đã thử Snoop rồi bỏ |
| P3 | | | | | |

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

## 4. Các nguồn có khớp nhau không

Data nói: học viên sai 1/5 câu ôn tập, đã thấy đáp án, và sau đó gần như không quay lại video của bài. Người dùng nói: __ *(điền sau phỏng vấn — đặc biệt: đọc lời giải xong đã hiểu chưa, có tìm lại đoạn giảng không, vì sao có / không bấm "Hỏi Snoop")*. Khớp / lệch ở đâu, vì sao: __

## 5. Kết luận

- **Giả thuyết 1** (trợ giảng dưới video trả lời thiếu căn cứ): **đạt một vế, nhóm đổi hướng** — vế "không có mốc trích dẫn" đạt ngưỡng ≥10% (231/604 = 38,2% câu trả lời từ 13/11), vế thiếu ngữ cảnh không đạt (101/1245 = 8,1%). Đổi hướng vì trợ giảng đã có tính năng trích mốc (373/604 = 61,8%), "không có mốc" không đồng nghĩa thiếu căn cứ, và phần ôn tập cuối ngày có chỗ đau lớn hơn.
- **Giả thuyết 2** (sai câu ôn tập cuối ngày, không được chỉ về đúng đoạn giảng): data **ủng hộ phần hành vi** (20,3% sai lần đầu, 12,3% quay lại video bài sau khi sai); **chưa kiểm** phần "vì sao" và hậu quả trên lớp → chờ phỏng vấn.
- Điều vẫn chưa biết: học viên có thấy cần quay lại đoạn giảng không, hay đọc lời giải là đủ.

## Lịch hẹn (dùng cho CP2 — chỉ ghi vai và giờ, không tên)

| Vai | Giờ hẹn | Đã xong? |
|---|---|---|
| | | |
