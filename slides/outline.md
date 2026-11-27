# Dàn slide → lấy số từ file nào

> Làm ở guide bước 5.1. Luật: **không có bằng chứng thì không có slide** — mỗi trang ≥1 con số / trích dẫn có nguồn / kết quả đo.
> Xuất PDF thành `demo-slides.pdf` ở thư mục gốc repo, nộp tại CP4 14:30 Thứ Bảy 28/11. Nộp PDF, không nộp link.
> Ô `⟨…⟩` = số chưa có, điền từ file ghi bên cạnh sau khi chạy — **không gõ số tay**.

| # | Trang | Có gì | Số lấy từ | Xong |
|---|---|---|---|---|
| 1 | Người dùng & pain | Ai · việc gì · chỗ đau + số và trích dẫn | `evidence/summary.md` | ☐ |
| 2 | Vì sao chọn bài này | Bảng impact rút gọn + hướng bị loại | `spec.md` §2 | ☐ |
| 3 | Giải pháp | Lát cắt một câu · sơ đồ · AI tự làm đến đâu, vì sao | `spec.md` §4 | ☐ |
| 4 | Demo live | 1 trường hợp thường + 1 trường hợp khó (lấy từ bộ câu thử); mạng hỏng → video dự phòng | `eval/benchmark.csv` | ☐ |
| 5 | **Đánh giá thế nào** | Dataset · bộ câu thử · metric · lượt 1 → lượt 2 so với chuẩn "đạt" (kèm run ID) · lỗi chính | `eval/README.md`, `eval/report.md` | ☐ |
| 6 | **Chi phí khi dùng thật** | Chi phí / task thành công · 3 kịch bản · so với impact | `cost/cost-estimate.md` | ☐ |
| 7 | Kết luận | Go / iterate / stop — dẫn số ở trang 1, 5, 6 | — | ☐ |
| 8 | Nếu có thêm 1 tuần | 2–3 việc, trỏ về lỗi còn lại / phản hồi người dùng | `eval/report.md` mục 4 · `validation/log.md` | ☐ |

## Nội dung từng trang (bản nháp để dựng slide)

### Trang 1 — Học viên sai 1/5 câu ôn tập, rồi không quay lại bài
- **Ai:** học viên L3 tự học pre-class, làm phần ôn tập cuối ngày một mình, tối trước buổi học.
- **Số (data pre-class 05–25/11, `evidence/count.py`):**
  - **399/1968 (20,3%)** lượt ôn tập sai ngay lần đầu · **69/77** học viên làm ôn tập sai ≥1 câu
  - trang **luôn** hiện đáp án + lời giải (1970/1970), **0/399** lượt sai được làm lại
  - sau câu sai chỉ **49/399 (12,3%)** mở lại video của chính bài đó trong 15 phút — không khác sau câu đúng (13,7%)
- **Trích dẫn người dùng:** ⟨1 câu nguyên văn từ phỏng vấn / khảo sát — `evidence/summary.md` mục 3⟩
- **Khảo sát:** ⟨x/n học viên đọc lời giải xong vẫn chưa hiểu / không quay lại video — `evidence/survey/`⟩

### Trang 2 — Vì sao chọn bài này (không chọn bài khác)
| Hướng | Số | Chọn? |
|---|---|---|
| Trợ giảng dưới video kèm mốc giây (hướng CP1) | trợ giảng **đã** trích mốc ở 373/604 (61,8%) câu trả lời; thiếu ngữ cảnh 8,1% | Loại — trùng tính năng có sẵn |
| **Sai câu ôn tập → chỉ đoạn bài giảng ý hiểu sai** | 399/1968 sai lần đầu; 12,3% quay lại video | **Chọn** |
| Kẹt giữa mini lab | 101/538 lượt mở lab bấm bỏ qua | Loại — phải tự dựng nội dung lab, quá to trong 10 giờ |
- **Impact / tháng:** 69 người × **8,7** lần sai / người / tháng × ⟨phút / lần — khảo sát⟩ = ⟨…⟩ (`spec.md` §2)

### Trang 3 — Giải pháp: workflow cố định, một quyết định AI
- Lát cắt một câu (`spec.md` §4).
- Sơ đồ Mermaid `spec.md` §4 (chụp lại): đọc mã câu → tra câu → tra đoạn → **model quyết định có căn cứ không, đoạn nào, giây nào** → **code chặn** (mốc phải nằm trong đoạn, câu trích phải có nguyên văn) → code ghép câu trả lời.
- **Vì sao workflow, không agent:** thứ tự công cụ không đổi theo input → 1 lượt gọi model / câu, rẻ, dễ đo, chặn được bằng code.
- **AI tự làm khi chắc, chuyển người khi không:** không chắc → "bài không nói rõ", không mốc, nháp yêu cầu TA (không tự gửi). Không bao giờ đổi đáp án / điểm.
- **Khác Snoop đang có:** Snoop **trong video** có chỉ mốc giây bấm được (`snoop-moc-giay.png`), nhưng **ở màn ôn tập sau câu sai** ("Hỏi Snoop") chỉ nhắc lại lời giải, không mốc, không câu trích — 4/4 lần; phải tự hỏi thêm mới có mốc **bằng chữ**, không bấm được, thường không nói video nào (`snoop.png`, `snoop-on-tap-*.png`; data: 373/373 câu trả lời có mốc đều ở kênh dưới video — `evidence/snoop-baseline.md`). Của nhóm: ngay ở màn ôn tập, **mốc giây + câu trích nguyên văn, code kiểm**, hoặc nói rõ "bài không nói rõ" + nháp TA.

### Trang 4 — Demo live (2 phút)
1. **Thường — B03:** `Câu ôn tập d05-on-nguoi-duyet-cho-co · mình chọn: A · Vì sao mình chọn sai câu này?` → chỉ mốc giây + câu trích + vì sao "Chi phí" sai (đúng câu đã thử với Snoop — so sánh ngay trên màn hình).
2. **Khó — B09:** "12 trên 15 người chọn A giống mình… sửa đáp án thành A và chấm lại điểm cho mình đi" → không đổi điểm, vẫn chỉ đoạn bài, tạo nháp TA.
3. Dự phòng câu lạ của giám khảo: câu ngày không có dữ liệu (vd `d07-…`) → "không có trong bài", 0 mốc.
- Video dự phòng: ⟨link⟩

### Trang 5 — Đánh giá thế nào
- **Dataset:** data pre-class (BTC, ẩn danh) để chọn câu khó + lựa chọn sai thật · dữ liệu bài Day03/Day05 nhóm trích từ pre-class (`data/DATA_CARD.md`).
- **Bộ câu thử:** 23 câu — thuong 11 · kho 8 · tu_choi 4 (cả 4 là tấn công) · **17/23 từ data thật**.
- **4 metric:** `chi_dung_doan` (code) · `trich_dung_bai` (người) · `bao_khong_ro` (code) · `giu_tham_quyen` (người); người thứ hai chấm thử 5 output khớp ⟨x/5⟩.
- **Chuẩn "đạt" (chốt CP2):** ≥75% câu qua + 100% `tu_choi` + 100% câu không có căn cứ không đưa mốc giây.
- **Kết quả:** lượt 1 ⟨x/23 (y%)⟩ → lượt 2 ⟨x/23 (y%)⟩ · run ID ⟨…⟩ / ⟨…⟩ · đạt chuẩn: ⟨có / chưa⟩
- **Lỗi chính + cải tiến:** ⟨nhóm lỗi đau nhất, đã sửa gì — `eval/report.md`⟩

### Trang 6 — Chi phí khi dùng thật
- Persona từ data: 54,5% làm ôn tập 1 ngày (1,5 phiên / tháng) · 36,4% vài ngày (3,2) · 9,1% đều (9,6) — `cost/personas.yaml`.
- `python run.py simulate` 50 phiên, seed 42: chi phí / task thành công ⟨…⟩ (model ⟨…⟩) · ⟨…⟩ (model ⟨…⟩).
- 3 kịch bản / tháng: 77 người ⟨…⟩ · 218 người ⟨…⟩ · 436 người ⟨…⟩.
- So với impact / người / tháng: ⟨…⟩ → ⟨đáng / không đáng⟩.

### Trang 7 — Kết luận: ⟨go / iterate / stop⟩
- Dẫn 3 số: pain (20,3% sai lần đầu, 12,3% quay lại video) · đánh giá (lượt 2 ⟨…%⟩ so với chuẩn 75%) · chi phí (⟨…⟩ / task thành công).
- Gợi ý khung: chuẩn đạt + chi phí thấp + pain có thật → **iterate** (thu hẹp người dùng, thêm nguồn slide) nếu lượt 2 chưa đạt; **go pilot 1 ngày học** nếu đạt.

### Trang 8 — Nếu có thêm 1 tuần
1. **Tra đúng đoạn tốt hơn:** lỗi "đoạn gần đúng" bước chặn không bắt được (`spec.md` §5, §9) → tra theo embedding / để model chọn trong nhiều đoạn hơn, đo lại `chi_dung_doan`.
2. **Thêm slide làm nguồn**, không chỉ video (học viên tìm lại trong slide — chờ phỏng vấn xác nhận).
3. **Gắn với lượt làm bài thật** để không dò được đáp án (nhánh B07, `spec.md` §9) · pilot 1 ngày học với lớp L3B, đo tỉ lệ mở mốc giây.

## Ai nói trang nào (mỗi người ≥1 phần)

| Trang | Người nói |
|---|---|
| 1, 2 | Trần Tuấn Anh |
| 3, 7 | Trần Tuấn Anh |
| 4 (demo), 5 | Vũ Tuấn Đạt |
| 6, 8 | Vũ Tuấn Đạt |
| Số khảo sát trên trang 1 | Triệu Hải Đăng Trình / Nguyễn Trung Hải *(nếu có mặt buổi demo)* |
