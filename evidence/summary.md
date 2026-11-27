# Tổng hợp bằng chứng pain

> Guide bước 1.2, xong trước **CP3 10:00 Thứ Bảy 28/11**. Chấm ở rubric R1.
> Giả thuyết: `evidence/hypothesis.md` (giả thuyết 1 — trợ giảng dưới video; giả thuyết 2 — sai câu ôn tập cuối ngày).

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ | `evidence/data-mining.md` · script `evidence/count.py` |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ đang làm (gọi thoại / gặp trực tiếp) | `evidence/interviews/P1.md`… · bộ câu hỏi `cau-hoi.md` |
| Khảo sát (≥20 người ngoài nhóm, đúng người dùng) | ☐ đang làm | `evidence/survey/questions.md` |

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
| P1 | | | | | |
| P2 | | | | | |
| P3 | | | | | |

## 3. ≥5 trích dẫn hoặc ví dụ nguyên văn (có nguồn, bỏ tên)

Ví dụ pain từ data (mã dòng `answers.csv`, đã ẩn danh — lượt sai lần đầu ở câu khó, đã thấy đáp án, **không mở lại video của bài trong 15 phút**; chép từ `evidence/data-mining.md` mục 4, tái lập bằng `python evidence/count.py <data/preclass>`):
1. `A00515` · câu `d04-on-cot-hai` (sai 11/27 lượt lần đầu) · 09/11 16:50 UTC — data dòng `A00515`
2. `A00295` · câu `d04-on-cot-hai` · 10/11 02:02 UTC — data dòng `A00295`
3. `A00833` · câu `d04-on-cot-hai` · 10/11 07:52 UTC — data dòng `A00833`
4. `A00653` · câu `d03-on-tong-5-diem` (sai 12/20 lượt lần đầu) · 10/11 10:36 UTC — data dòng `A00653`
5. `A03563` · câu `d03-on-tong-5-diem` · 10/11 10:49 UTC — data dòng `A03563`
6. Câu `d05-on-cot-canvas`: 12/15 lượt lần đầu sai, **cả 12 lượt sai đều chọn A** — `events.csv` `answer_submitted`, trường `chosen`: nhiều học viên hiểu sai **giống nhau**

**Bối cảnh hệ thống hiện tại** (không phải ví dụ pain của học viên — quan sát công cụ đang có): Trợ giảng Snoop **ở màn ôn tập sau câu sai** (nút "Hỏi Snoop", thử 27/11, ảnh `evidence/screenshots/snoop.png`): chạm đúng lựa chọn sai, nhắc lại ý lời giải, **không có mốc giây hay câu trích từ bài** (4/4 lần thử); học viên phải tự hỏi thêm "đoạn nào, mốc giây mấy?" thì Snoop mới nói mốc **bằng chữ**, không bấm được, 2/3 lần không nói video nào (ảnh `snoop-on-tap-*.png`). Đối chiếu: khi đang **trong video** và hỏi thẳng nội dung, Snoop **có** đưa nút mốc bấm được (`evidence/screenshots/snoop-moc-giay.png`); data: cả 373 câu trả lời có mốc đều ở kênh hỏi dưới video, kênh hỏi lúc ôn tập 0 dòng — `evidence/snoop-baseline.md`

Trích lời người được phỏng vấn *(điền nguyên văn từ `P1.md`…, bỏ tên)*:
7. "…" — P1
8. "…" — P2

## 4. Các nguồn có khớp nhau không

Data nói: học viên sai 1/5 câu ôn tập, đã thấy đáp án, và sau đó gần như không quay lại video của bài (12,3%). Người dùng nói: __ *(điền sau phỏng vấn / khảo sát — đọc lời giải xong đã hiểu chưa, có tìm lại đoạn giảng không, vì sao có / không bấm "Hỏi Snoop")*. Khớp / lệch ở đâu, vì sao: __

## 5. Kết luận

- **Giả thuyết 1** (trợ giảng dưới video trả lời thiếu căn cứ): **đạt một vế, nhóm đổi hướng** — vế "không có mốc trích dẫn" đạt ngưỡng ≥10% (231/604 = 38,2% câu trả lời từ 13/11), vế thiếu ngữ cảnh không đạt (101/1245 = 8,1%). Đổi hướng vì trợ giảng đã có tính năng trích mốc (373/604 = 61,8%), "không có mốc" không đồng nghĩa thiếu căn cứ, và phần ôn tập cuối ngày có chỗ đau lớn hơn.
- **Giả thuyết 2** (sai câu ôn tập cuối ngày, không được chỉ về đúng đoạn giảng): data **ủng hộ phần hành vi** (20,3% sai lần đầu, 12,3% quay lại video bài sau khi sai); **chưa kiểm** phần "vì sao" và hậu quả trên lớp → chờ phỏng vấn và khảo sát.
- Điều vẫn chưa biết: học viên có thấy cần quay lại đoạn giảng không, hay đọc lời giải là đủ.

## Lịch hẹn (dùng cho CP2 — chỉ ghi vai và giờ, không tên)

| Vai | Giờ hẹn | Đã xong? |
|---|---|---|
| | | |
