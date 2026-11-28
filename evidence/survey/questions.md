# Khảo sát — bộ câu hỏi, kênh gửi, giờ mở / chốt

> Guide bước 1.2. Ngưỡng: **≥20 người ngoài nhóm, đúng người dùng** (học viên L3), giữ log đủ câu hỏi và từng câu trả lời.
> Hỏi **hành vi đã xảy ra**, không giới thiệu sản phẩm của nhóm, không hỏi "có thích không".

- **Tên form:** Khảo sát 2 phút: phần ôn tập cuối ngày trên pre-class
- **Mô tả đầu form:** "Nhóm mình đang tìm hiểu cách các bạn làm phần ôn tập cuối ngày trên pre-class. 2 phút, không hỏi tên, không thu email. Cảm ơn bạn!"
- **Cài đặt:** Settings → Responses → Collect email addresses: **Do not collect** · tắt "Limit to 1 response" (không bắt đăng nhập)
- **Kênh gửi:** Chưa có bằng chứng xác minh trong dữ liệu đã truy cập.
- **Mở:** Chưa xác minh. Không dùng thời điểm phản hồi đầu tiên để khẳng định giờ mở form.
- **Chốt:** Chưa xác minh; dữ liệu đọc được vẫn có phản hồi đến 28/11/2026 13:01:31, nên không khẳng định form đã đóng.
- **Nguồn dữ liệu:** Google Sheet “Khảo sát 2 phút: phần ôn tập cuối ngày trên pre-class (Câu trả lời)”, ID 1_7D4mso0IQGTMVFKb3XWpeILviLJP1pmVLUS0Q_lqPM, GID 582832945; range đọc lại có 22 phản hồi, gồm 20 dòng L3 và 2 dòng “Khác”.
- **Người phụ trách:** Triệu Hải Đăng Trình, Nguyễn Trung Hải.
- **Trạng thái:** Đã đọc và lưu bản đã ẩn danh tại evidence/survey/results.csv; đủ 20 dòng phiếu L3 theo nguồn, nhưng chưa xác minh độc lập mỗi dòng là một học viên khác nhau.
- **Cài đặt theo yêu cầu trong docs/viec-trinh-hai.md:** Limit to 1 response = chưa xác minh; không thu email = chưa xác minh từ metadata được đọc.

## Câu hỏi

| # | Câu hỏi (giữ nguyên chữ) | Kiểu | Lựa chọn |
|---|---|---|---|
| 1 | Bạn là: | Chọn một · bắt buộc | Học viên L3A · Học viên L3B · Khác |
| 2 | Trong 2 tuần qua, bạn đã làm phần ôn tập cuối ngày trên pre-class bao nhiêu ngày? | Chọn một · bắt buộc | 0 ngày · 1 ngày · 2–3 ngày · 4 ngày trở lên |
| 3 | Nếu 0 ngày: vì sao bạn không làm? | Đoạn ngắn · không bắt buộc | — |
| 4 | Lần gần nhất bạn làm ôn tập cuối ngày là khi nào? | Chọn một | Hôm nay · Trong tuần này · Tuần trước · Lâu hơn · Chưa làm bao giờ |
| 5 | Lần gần nhất đó, bạn trả lời sai khoảng mấy câu? | Chọn một | 0 · 1 · 2 · 3 · 4 trở lên · Không nhớ |
| 6 | Sau khi thấy đáp án đúng của câu bạn làm sai, bạn đã làm gì? (chọn tất cả việc bạn ĐÃ làm) | Hộp kiểm | Đọc lời giải rồi làm câu tiếp · Bấm "Hỏi Snoop" · Quay lại xem video bài đó · Hỏi bạn / hỏi trên Discord · Hỏi ChatGPT / AI khác · Không làm gì thêm · Khác |
| 7 | Đọc lời giải xong, bạn đã hiểu vì sao mình sai chưa? | Chọn một | Hiểu rõ · Hiểu một phần · Chưa hiểu · Không đọc lời giải · Không nhớ |
| 8 | Nếu bạn có quay lại video: tìm được đúng đoạn giảng ý đó mất bao lâu? | Chọn một | Không quay lại video · Dưới 1 phút · 1–3 phút · 3–5 phút · Trên 5 phút · Không tìm được |
| 9 | Đến buổi học trên lớp hôm sau, ý của câu bạn làm sai đó: | Chọn một | Đã hiểu · Vẫn chưa chắc · Quên mất · Không nhớ |
| 10 | Kể ngắn lần gần nhất bạn làm sai một câu ôn tập: sai câu gì, sau đó bạn làm gì, điều gì khó chịu nhất? | Đoạn văn · không bắt buộc | — |

Không thêm câu hỏi tên, email, SĐT, mã học viên.

## Lưu kết quả (sau khi chốt)

- Google Forms → Responses → biểu tượng Sheets → File → Download → CSV → lưu thành `evidence/survey/results.csv`.
- **Xoá cột Timestamp** (giữ ngày nếu cần, bỏ giờ phút) và mọi cột nhận ra người trả lời trước khi commit. Bản gốc không commit.
- Lọc người dùng đúng: chỉ đếm dòng câu 1 = L3A / L3B; câu 6–9 chỉ đếm người có câu 2 ≠ 0 ngày.
- Số chính (x/n, n ≥ 10 mới ghi %) + ≥3 câu trả lời nguyên văn câu 10 → chép sang `evidence/summary.md`.
