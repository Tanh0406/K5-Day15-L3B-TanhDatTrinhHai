# Giả thuyết — viết TRƯỚC khi tìm bằng chứng (5 phút, commit ngay)

> Điền ở guide bước 1.1. Ôn lại: ngày 2 · lab ngày 2.
> Viết **trước** khi đọc dòng data đầu tiên hay hỏi người đầu tiên, để không sửa cho khớp kết quả. Kết quả ngược giả thuyết vẫn đủ điểm nếu số là thật.

- Ngày giờ viết: 27/11/2026, trước CP1 (17:00), trước khi phỏng vấn người đầu tiên và trước khi chạy script đếm chính thức trên `data/preclass/`.
- Người dùng chính (một vai cụ thể): học viên L3 khoá AI20K K5 đi làm ban ngày, buổi tối mới tự xem video pre-class trước buổi học.
- **Mình nghĩ:** học viên L3 đi làm gặp khó khi **gặp một đoạn không hiểu lúc đang xem video pre-class buổi tối** vì **câu trả lời họ nhận được (hỏi trợ giảng dưới video, hỏi bạn, tự tra) không chỉ về đúng chỗ trong bài, hoặc trả lời chung chung ngoài nội dung bài**, hậu quả là **phải tua đi tua lại tìm đoạn liên quan hoặc bỏ qua, mất thời gian buổi tối và đến lớp vẫn chưa nắm ý chính của bài**.
- **Có thể còn cách giải thích khác:**
  - Học viên không kẹt vì câu trả lời thiếu căn cứ mà vì **thiếu thời gian**: xem dồn, xem tốc độ cao, bỏ dở video (pain nằm ở thời gian chứ không ở việc hỏi đáp).
  - Học viên **ít hỏi** dưới video (hỏi Discord / ChatGPT riêng / hỏi bạn), nên lượt tua video không liên quan đến câu trả lời của trợ giảng.
  - Tua video là để **xem lại chủ động / bỏ qua phần đã biết**, không phải dấu hiệu kẹt.
- **Mình đúng nếu thấy:**
  - Phỏng vấn: **≥2/3 người** (trên ≥3 học viên L3 ngoài nhóm) kể được **≥1 lần cụ thể trong 1 tháng qua** họ hỏi / tìm cách hiểu một đoạn trong video pre-class mà câu trả lời không chỉ về đúng chỗ trong bài, nên phải tua lại tìm hoặc bỏ qua.
  - Đào data: **≥10%** lượt trợ giảng dưới video trả lời bị ghi thiếu ngữ cảnh bài hoặc không có mốc trích dẫn trong bài (`agent_replied`: `missing_context`, `moc_trich_dan`), **hoặc** **≥20%** lượt hỏi dưới video có `video_seeked` trong vòng 2 phút sau khi nhận trả lời. Cách đếm (đếm gì · trên tập nào · lọc gì · mẫu số) ghi trước trong `evidence/data-mining.md` rồi mới chạy.
  - Nếu cả hai ngưỡng đều không đạt → giả thuyết sai, ghi lại và đổi hướng (vd. sang pain "thiếu thời gian xem bài").
- **Nguồn sẽ dùng** (≥1 nguồn đạt ngưỡng, guide 1.2): [x] đào data · [x] phỏng vấn ≥3 · [ ] khảo sát ≥20 — nguồn chính: **đào data `data/preclass/`** (`chat.csv`, `events.csv`, `answers.csv`) · nguồn để kiểm lại: **phỏng vấn ≥3 học viên L3 ngoài nhóm** (hỏi vì sao, kiểm lại điều đào được).
