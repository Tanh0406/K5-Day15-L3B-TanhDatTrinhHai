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

### Kết quả giả thuyết 1 *(ghi 27/11/2026 18:23, sau khi chạy `evidence/count.py` — số ở `evidence/data-mining.md`)*

- **Data, vế "thiếu ngữ cảnh":** 101/1245 (8,1%) lượt trợ giảng trả lời bị ghi `missing_context` (Đ8) → **dưới** ngưỡng 10%.
- **Data, vế "không có mốc trích dẫn":** trợ giảng có ≥1 mốc trong 373/604 lượt từ 13/11 (Đ9) → 231/604 (38,2%) không có mốc, **trên** ngưỡng 10% nếu đọc đúng câu chữ ngưỡng đã viết. Ghi thật: theo câu chữ, ngưỡng data của giả thuyết 1 **đạt một vế**.
- **Data, vế tua video ≤2 phút sau khi nhận trả lời:** chưa đếm.
- **Phỏng vấn:** chưa làm theo giả thuyết 1.
- **Kết luận:** giả thuyết 1 **không bị bác hẳn, nhưng nhóm đổi hướng** vì: (1) trợ giảng hiện tại **đã** trích mốc giây trong 61,8% câu trả lời từ 13/11, nên khoảng trống còn lại nhỏ và là tính năng đã có; (2) phần thiếu ngữ cảnh chỉ 8,1%; (3) data cho thấy một chỗ đau lớn hơn ở phần ôn tập cuối ngày (giả thuyết 2). Không phải mọi câu trả lời đều cần mốc, nên 38,2% "không có mốc" không đồng nghĩa 38,2% trả lời thiếu căn cứ.

---

## Giả thuyết 2 *(viết 27/11/2026 18:23)*

> **Ghi thật thứ tự:** giả thuyết 2 được viết **sau** khi nhóm đã quét thăm dò `data/preclass/` (~17:20–18:10) và đã thấy sơ bộ các số Đ1–Đ7, và sau khi thử trực tiếp trang pre-class (ảnh `evidence/screenshots/`). Vì vậy phần **data** dưới đây chỉ là mô tả điều đã thấy, **không** dùng để "xác nhận" giả thuyết; phần **kiểm thật** là phỏng vấn, viết ngưỡng trước khi hỏi người đầu tiên.

- **Người dùng chính:** học viên L3 khoá AI20K K5 tự học pre-class và làm phần ôn tập cuối ngày một mình, trước buổi học trên lớp.
- **Mình nghĩ:** học viên L3 gặp khó khi **vừa làm sai một câu ôn tập cuối ngày** vì **trang chỉ hiện đáp án đúng và một lời giải chung, không nói vì sao lựa chọn của mình sai và không chỉ về đoạn bài giảng ý đó**, nên họ đọc lướt rồi bấm "Câu tiếp theo" mà không quay lại bài; hậu quả là **chỗ hiểu sai không được sửa trước buổi học**.
- **Đã thấy trong data (mô tả, không phải kiểm):** 399/1968 (20,3%) lượt sai lần đầu · 69/77 học viên làm ôn tập sai ≥1 câu · 1970/1970 lượt thấy đáp án ngay · 0/399 lượt sai làm lại · sau câu sai 49/399 (12,3%) mở lại video của bài đó trong 15', không khác sau câu đúng (13,7%).
- **Có thể còn cách giải thích khác:**
  - Đọc lời giải là **đã hiểu đủ** — không cần xem lại bài (khi đó pain nhỏ, data "không quay lại video" là bình thường).
  - Học viên quay lại học bằng cách khác: đọc slide, hỏi bạn, hỏi Discord, xem lại muộn hơn 15 phút hoặc trên thiết bị khác.
  - Sai vì **câu hỏi / bài giảng có vấn đề** chứ không vì học viên hiểu sai (vd `d05-on-cot-canvas` 12/12 lượt sai cùng chọn A) — khi đó người cần giúp là TA / người soạn bài.
  - Học viên **không quan tâm** ôn tập (làm cho xong), nên giải thích thêm cũng không đọc — giống việc ít bấm "Hỏi Snoop".
- **Mình đúng nếu thấy (phỏng vấn ≥3 học viên L3 ngoài nhóm, hỏi chuyện lần gần nhất trong 1 tháng qua):**
  - **≥2/3 người** kể được một lần cụ thể sai câu ôn tập mà đọc đáp án + lời giải xong **vẫn chưa rõ mình sai ở đâu**, **và**
  - trong số đó, **≥2 người** hoặc đã không quay lại bài, hoặc quay lại nhưng **phải tự tìm đoạn giảng** (kể được mất bao lâu).
  - **Sai nếu:** ≥2/3 người nói đọc lời giải là đủ hiểu, hoặc không nhớ được lần nào → ghi giả thuyết 2 sai, giữ số thật, cân nhắc thu hẹp sang nhánh "câu nhiều người sai giống nhau → báo TA".
- **Câu hỏi phỏng vấn đã chốt:** *"Lần gần nhất sai câu ôn tập cuối ngày, đọc lời giải xong bạn đã hiểu chưa? Có quay lại xem video không, tìm đoạn đó mất bao lâu?"* · *"Bạn có bấm Hỏi Snoop không? Vì sao có / không?"*
- **Nguồn:** [x] đào data (đã chạy, mô tả hành vi) · [x] phỏng vấn ≥3 (kiểm "vì sao") · [x] khảo sát ≥20 (đếm "bao nhiêu người như vậy"; form ở `evidence/survey/questions.md`).

### Ngưỡng khảo sát cho giả thuyết 2 *(viết 27/11/2026 19:03 — TRƯỚC khi form mở, chưa có phiếu trả lời nào)*

- **Tập đếm (ghi trước):** chỉ phiếu có câu 1 = "Học viên L3A" hoặc "Học viên L3B", **và** câu 2 ≠ "0 ngày" (có làm ôn tập), **và** câu 5 ∈ {1, 2, 3, 4 trở lên} (lần gần nhất có sai ≥1 câu). Gọi số phiếu này là **n**. Người trong nhóm không điền form.
- **Mình đúng nếu thấy (cả hai):**
  - **Câu 7:** trong n phiếu, bỏ phiếu chọn "Không đọc lời giải" / "Không nhớ" → còn n7; **≥50% của n7** chọn "Hiểu một phần" hoặc "Chưa hiểu".
  - **Câu 6:** **≥60% của n** **không** tick "Quay lại xem video bài đó".
- **Sai nếu:** câu 7 có >50% của n7 chọn "Hiểu rõ" → đọc lời giải là đủ, pain nhỏ hơn nhóm nghĩ; ghi thật, giữ số.
- **Chỉ để mô tả, không dùng làm ngưỡng:** câu 8 (thời gian tìm lại đoạn giảng), câu 9 (đến lớp còn nhớ không), tỉ lệ tick "Bấm Hỏi Snoop" ở câu 6.
- **Điều kiện ghi %:** tổng phiếu hợp lệ (câu 1 = L3A / L3B) ≥20 mới tính là đạt ngưỡng nguồn khảo sát; n < 10 thì chỉ ghi x/n, không ghi %.
