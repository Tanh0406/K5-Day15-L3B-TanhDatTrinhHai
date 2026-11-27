# Đào data — cách đếm và kết quả

> Người làm: Vũ Tuấn Đạt (có dùng Claude Code viết script, xem `docs/ai-usage.md`). Chạy lại: `python evidence/count.py <thư mục data/preclass của repo đề>`.
> Repo chỉ chứa số đã tổng hợp và mã dòng ví dụ (mã đã ẩn danh) — không chép file data BTC, không in mã học viên.

## 0. Thứ tự đã làm (ghi thật)

1. 27/11 trước 17:00 — viết **giả thuyết 1** (`evidence/hypothesis.md`): trợ giảng dưới video trả lời thiếu căn cứ.
2. 27/11 ~17:20–18:00 — **quét thăm dò** `data/preclass/` để đọc dữ liệu (mục 2). Quét này cho thấy giả thuyết 1 yếu (Đ8, Đ9) và mở ra hướng câu ôn tập cuối ngày.
3. 27/11 ~18:10 — chốt lát cắt mới, viết **giả thuyết 2** và cách đếm ở mục 1, rồi chạy `evidence/count.py`.

Vì quét thăm dò làm trước khi viết cách đếm của hướng mới, các số Đ2–Đ7 nhóm **đã thấy sơ bộ** trước khi chốt cách đếm. Cách đếm dưới đây không đổi sau lần chạy chính thức.

## 1. Cách đếm

- **Data dùng:** `data/preclass/` của repo đề — `answers.csv`, `events.csv` — 05/11/2026 → 25/11/2026 (Day01–Day13).
- **Tập chính:** `answers.csv` dòng `nguon = pre_post_post` (bài ôn tập cuối ngày). "Lượt lần đầu" = `lan_thu = 1` và `was_correct` là `True` / `False`.
- **Đếm gì:**

| Mã | Đếm gì | Mẫu số |
|---|---|---|
| Đ1 | Học viên có ≥1 lượt ôn tập | Học viên có hoạt động (có ≥1 dòng `events.csv`) = 436, **không** dùng 721 tài khoản |
| Đ2 | Lượt lần đầu bị sai | Mọi lượt lần đầu có chấm đúng / sai |
| Đ3 | Học viên có ≥1 lượt lần đầu sai | Học viên có làm ôn tập |
| Đ4 | Lượt có `co_feedback = True` (thấy đáp án hay lời giải ngay sau khi trả lời) | Mọi lượt ôn tập (cả `lan_thu` 1 và 2) |
| Đ5 | Lượt sai lần đầu có lượt `lan_thu = 2` cùng học viên, cùng câu | Lượt sai lần đầu |
| Đ6 | Lượt có `video_opened` / `video_seeked` của cùng học viên trong **15 phút** sau `created_at` — tách (a) video bất kỳ, (b) video có cùng `lesson_id` | Lượt sai lần đầu; so với lượt đúng lần đầu |
| Đ7 | Câu "khó": ≥10 lượt lần đầu và ≥40% sai | Câu có ≥10 lượt lần đầu |
| Đ8, Đ9 | Bối cảnh giả thuyết 1 (trợ giảng dưới video) | Dòng `agent_replied` có khoá tương ứng; Đ9 chỉ từ 13/11 vì khoá `moc_trich_dan` chỉ có từ ngày đó |
| Đ10 | Lượt sai lần đầu / học viên có sai, quy ra tháng (× 30 / số ngày từ lượt ôn tập đầu tới cuối) | Học viên có ≥1 lượt sai |
| Đ11 | Nhóm học viên theo số ngày có làm ôn tập (1 · 2–3 · ≥4 ngày, ngày UTC); mỗi nhóm: phiên / người / tháng, lượt sai / phiên | Học viên có làm ôn tập; một phiên = một ngày làm ôn tập |
| Đ12 | Mini lab: dòng `lab_completed` có `skipped = true`; trong đó `steps_done = 0`; thêm bản tính theo cặp (học viên, lab) giữ lượt cuối; số học viên có `lab_opened` | Mọi dòng `lab_completed` (bối cảnh hướng C ở `spec.md` §2) — thêm 28/11 sau khi Tanh quét thăm dò, **không** dùng để chọn lát cắt |

- **Script:** `evidence/count.py` (thư viện chuẩn Python).

## 2. Đọc trước, đếm sau

Đã đọc `README.md`, `column_dictionary.csv`, `event_types.csv` và các dòng đầu mỗi file. Các kiểu hành vi thấy được:
- Học viên hỏi trợ giảng dưới video: 1.260 lượt từ 145 / 436 học viên; từ 13/11 trợ giảng **đã** trích mốc giây trong phần lớn câu trả lời.
- Học viên mở video rất nhiều (431 người) nhưng chỉ một phần làm ôn tập cuối ngày.
- Ôn tập cuối ngày: trắc nghiệm, chấm ngay, **luôn hiện đáp án / lời giải** sau khi trả lời; gần như không có làm lại.
- `video_seeked` có `by = player` (kéo thanh video) và `by = link` (40 lượt, 39 từ 13/11 — nhiều khả năng là bấm mốc trích dẫn; chưa kiểm).
- Không có câu chữ học viên viết, không có nội dung câu hỏi / lựa chọn / lời giảng — chỉ có mã.

## 3. Kết quả (chạy `evidence/count.py` ngày 27/11/2026)

| Mã | Đếm gì | x / N | % |
|---|---|---|---|
| Đ1 | Học viên có làm ôn tập cuối ngày | 77/436 | 17,7% |
| Đ2 | Lượt ôn tập lần đầu bị **sai** | **399/1968** | **20,3%** |
| Đ3 | Học viên làm ôn tập có sai ≥1 câu | 69/77 | 89,6% |
| Đ4 | Lượt ôn tập thấy đáp án / lời giải ngay | 1970/1970 | 100% |
| Đ5 | Lượt sai lần đầu có làm lại cùng câu | 0/399 | 0% |
| Đ6a | Sau câu sai, mở / tua video bất kỳ trong 15' | 207/399 | 51,9% *(sau câu đúng: 891/1569 = 56,8%)* |
| Đ6b | Sau câu sai, mở / tua **video của chính bài đó** trong 15' | **49/399** | **12,3%** *(sau câu đúng: 215/1569 = 13,7%)* |
| Đ7 | Câu khó (≥10 lượt, ≥40% sai) | 10/83 | 12,0% — 4 câu Day05, 2 câu Day03 |
| Đ8 | Trợ giảng trả lời bị ghi thiếu ngữ cảnh | 101/1245 | 8,1% |
| Đ9 | Trợ giảng trả lời có ≥1 mốc trích dẫn (từ 13/11) | 373/604 | 61,8% |
| Đ9b | Trợ giảng trả lời **không** có mốc trích dẫn nào (từ 13/11) | 231/604 | 38,2% |
| Đ10 | Lượt sai / học viên có sai / tháng | 399/69 × 30/20 | **8,7 lần** |
| Đ11 | Làm ôn tập 1 ngày · 2–3 ngày · ≥4 ngày | 42/77 · 28/77 · 7/77 | 54,5% · 36,4% · 9,1% — 1,5 · 3,2 · 9,6 phiên / người / tháng; 2,88 · 2,42 · 2,96 lượt sai / phiên |
| Đ12 | Mini lab bị bấm bỏ qua · trong đó bỏ khi chưa làm bước nào · theo cặp (học viên, lab) | 102/453 · 74/102 · 99/442 | 22,5% · 72,5% · 22,4% — 147 học viên có mở ≥1 mini lab |

**Đọc kết quả:**
- 1/5 lượt ôn tập sai ngay lần đầu, và gần 9/10 học viên làm ôn tập gặp ít nhất một lần.
- Hệ thống luôn hiện đáp án, nhưng sau câu sai chỉ 12,3% quay lại video của bài đó — **không khác** sau câu đúng (13,7%). Data **không** cho thấy học viên tự tìm lại đoạn giảng sau khi sai.
- Giả thuyết 1 (trợ giảng thiếu căn cứ) **đạt một vế** ngưỡng ≥10%: Đ9b = 231/604 (38,2%) câu trả lời từ 13/11 không có mốc trích dẫn; vế thiếu ngữ cảnh chỉ Đ8 = 8,1%. Nhóm vẫn đổi hướng vì trợ giảng đã có tính năng trích mốc (Đ9 = 61,8%), "không có mốc" không đồng nghĩa thiếu căn cứ, và phần ôn tập cuối ngày có chỗ đau lớn hơn (Đ2, Đ6b) — xem `canvas.md` dòng "đã đổi gì", `evidence/hypothesis.md`.

## 4. Ví dụ cụ thể (mã dòng `answers.csv`, đã ẩn danh)

Lượt sai lần đầu ở câu khó, đã thấy đáp án, không quay lại video của bài trong 15 phút:
1. `A00515` · câu `d04-on-cot-hai` · 09/11 16:50 UTC
2. `A00295` · câu `d04-on-cot-hai` · 10/11 02:02 UTC
3. `A00833` · câu `d04-on-cot-hai` · 10/11 07:52 UTC
4. `A00653` · câu `d03-on-tong-5-diem` · 10/11 10:36 UTC
5. `A03563` · câu `d03-on-tong-5-diem` · 10/11 10:49 UTC

Thêm: câu `d05-on-cot-canvas` — 12/15 lượt lần đầu sai, **cả 12 lượt sai đều chọn A** (`events.csv` `answer_submitted`, trường `chosen`): nhiều học viên hiểu sai giống nhau.

## 5. Giới hạn của data

- Data cho biết học viên **làm gì**, không cho biết **vì sao**: không biết sau khi thấy đáp án họ đã hiểu chưa, hay hiểu sai rồi mang lên lớp.
- Chỉ 77/436 học viên làm ôn tập → số này nói về nhóm có làm ôn tập, **không** suy ra toàn khoá.
- "Mở / tua video trong 15 phút" là đo gián tiếp; học viên có thể xem lại muộn hơn, trên thiết bị khác, hoặc đọc slide thay vì xem video.
- Không có nội dung câu hỏi, lựa chọn, lời giải đang hiện → phải xem trực tiếp trên pre-class (ảnh ở `spec.md` §0).
- Câu khó có thể khó vì bài giảng chưa rõ **hoặc** vì câu hỏi có vấn đề — data không phân biệt được.

→ **Kiểm lại bằng phỏng vấn** (Trình, `evidence/interviews/`): *"Lần gần nhất sai câu ôn tập, đọc lời giải xong bạn đã hiểu chưa? Có quay lại xem video không, tìm đoạn đó mất bao lâu?"* · *"Bạn có bấm Hỏi Snoop không? Vì sao có / không?"*
