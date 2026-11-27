# Canvas — TanhDatTrinhHai · Track A

> Điền ở guide bước 1.4. CP1 17:00 Thứ Sáu 27/11: nộp bản đầu, đủ 7 dòng (dòng 4 được ghi giả thuyết + nguồn sẽ kiểm).
> CP2 19:30 Thứ Sáu 27/11: cập nhật (số bằng chứng đầu, lát cắt đã chốt) và điền dòng "Đã đổi gì so với CP1".

| # | Dòng | Nhóm điền |
|---|---|---|
| 1 | Track + lát cắt dự kiến | **Track A · EdTech, hướng A1 (tutor cho trang pre-class).** Lát cắt dự kiến: trợ giảng dưới video pre-class trả lời câu hỏi của học viên kèm mã đoạn / mốc giây trong bài, không có căn cứ thì nói "không có trong bài". |
| 2 | Người dùng chính (một vai cụ thể — không phải "học viên nói chung") | Học viên L3 khoá AI20K K5 đi làm ban ngày, buổi tối mới tự xem video pre-class trước buổi học, xem một mình, không có giảng viên bên cạnh. |
| 3 | Pain một câu: ai — đang làm gì — vướng đâu — hậu quả | Học viên L3 đi làm, tối mới xem video pre-class — gặp một đoạn không hiểu giữa video — câu trả lời nhận được (hỏi trợ giảng, hỏi bạn, tự tra) không chỉ về đúng chỗ trong bài nên phải tua đi tua lại tìm hoặc bỏ qua — mất thời gian buổi tối và đến lớp vẫn chưa nắm ý chính của bài. |
| 4 | Bằng chứng đầu — CP1: giả thuyết + nguồn sẽ kiểm · CP2: số đầu tiên + 1 trích dẫn | **Giả thuyết:** học viên hỏi giữa video thường nhận câu trả lời thiếu căn cứ trong bài, nên phải tua lại tìm hoặc bỏ qua. **Mình đúng nếu thấy:** ≥2/3 người được phỏng vấn kể được ≥1 lần như vậy trong 1 tháng qua, và trong data có tỉ lệ đáng kể lượt trả lời thiếu ngữ cảnh bài / học viên tua video ngay sau khi hỏi. **Nguồn sẽ kiểm:** (1) đào `data/preclass/` — `chat.csv`, `events.csv` (`agent_replied.missing_context`, `moc_trich_dan`, `video_seeked` sau `chat_sent`), cách đếm ghi trước trong `evidence/data-mining.md`; (2) phỏng vấn ≥3 học viên L3 ngoài nhóm, hỏi chuyện đã xảy ra trong 1 tháng qua. |
| 5 | **Lát cắt MỘT CÂU** (1 người dùng · 1 việc · 1 quyết định AI · 1 kết quả) | Một học viên L3 · hỏi một câu khi đang xem video pre-class · AI quyết định trả lời kèm mã đoạn / mốc giây làm căn cứ hay nói "không có trong bài" · học viên mở đúng đoạn đó để tự kiểm và hiểu tiếp bài. |
| 6 | AI tự làm đến đâu + 1 dòng lý do: sai thì ai chịu gì | **AI tự trả lời khi tìm được căn cứ trong bài, không có căn cứ thì nói "không có trong bài" và gợi ý hỏi TA.** Lý do: sai thì học viên học sai kiến thức (đắt), nhưng mọi câu trả lời kèm mã đoạn nên học viên tự kiểm được ngay; câu ngoài bài / xin làm hộ bài thì không trả lời. |
| 7 | Phân công có tên | **Trần Tuấn Anh** (đội trưởng): spec, canvas, nộp checkpoint, giữ mạch Pain → Impact · **Vũ Tuấn Đạt**: đào data `data/preclass/`, `evidence/data-mining.md` · **Triệu Hải Đăng Trình**: phỏng vấn học viên, `evidence/interviews/`, bộ câu thử · **Nguyễn Trung Hải**: bản chạy thử `codebase/`, nối model, mô phỏng chi phí. *(Theo guide: làm theo cặp, đổi việc mỗi chặng.)* |
| — | *(CP2)* Đã đổi gì so với CP1 | |
