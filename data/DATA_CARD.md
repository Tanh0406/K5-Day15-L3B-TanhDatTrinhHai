# Data card — dữ liệu bản chạy thử dùng

> Bản đầu CP2 (27/11/2026). Đủ ở CP3. Không commit nguyên tài liệu khoá hay nguyên file data BTC — chỉ đoạn trích ngắn, bản viết lại, số đã tổng hợp.

## Dataset 1 · Nhật ký pre-class (data BTC cấp)

| | |
|---|---|
| Dùng để làm gì | **Đào bằng chứng pain** (`evidence/data-mining.md`) · chọn câu ôn tập khó và lựa chọn sai hay gặp cho bộ câu thử (`source = data_that`) |
| Từ đâu | `data/preclass/` trong repo đề `VinUni-AI20k/K5-L3-Day15-AI-Product-Hackathon` — **không nằm trong repo này** |
| Xử lý những bước gì | Không sửa data. `evidence/count.py` đọc `answers.csv` (`nguon = pre_post_post`) và `events.csv` (`answer_submitted`, `video_opened`, `video_seeked`, `agent_replied`), chỉ in số tổng hợp và mã dòng đã ẩn danh |
| Số dòng / số đoạn | `answers.csv` 3.776 dòng (1.970 dòng ôn tập cuối ngày) · `events.csv` 107.709 dòng · 436 học viên có hoạt động |
| Phiên bản / ngày lấy | Commit `b568b95` của repo đề, lấy 27/11/2026 · data 05/11 → 25/11/2026 |
| Nhãn | **thật** (đã ẩn danh bởi BTC) |
| Giới hạn | Không có câu chữ học viên viết, không có nội dung câu hỏi / lựa chọn / lời giảng; chỉ 77/436 học viên làm ôn tập; không biết "vì sao" |

## Dataset 2 · Bài và câu ôn tập Day03, Day05 có mã đoạn

> **Trạng thái (cập nhật 28/11 ~01:40): xong** — 6/6 câu thật, 7/7 đoạn thật, 6 nhãn; `python eval/check_data.py` báo "Sẵn sàng chạy lượt 1". Day03 (Vũ Tuấn Đạt dựng, 27/11): 2 câu, 3 đoạn từ bài giảng 2 "Agentic Fit" (`d03-r2-v02`) và bài giảng 4 "ReAct" (`d03-r2-v04`). Day05 (Trần Tuấn Anh dựng, 28/11): 4 câu, 4 đoạn từ `d05-r2-v01`, `d05-r2-v02`, `d05-r2-v06`; vị trí đoạn gợi ý từ Snoop rồi người dựng mở video xác nhận. Đoạn lấy từ chữ trên slide + phụ đề CC thấy trong ảnh; dòng bị che **không** chép. Kiểm chéo nhãn (người kiểm khác người gán, xem video đúng đoạn): Day03 do Trần Tuấn Anh kiểm, Day05 do Vũ Tuấn Đạt kiểm — 6/6 khớp, không sửa nhãn nào. **Lưu ý:** trang pre-class đánh số ngày khác data — trang "D04 Từ chatbot đến agentic agent" = data `program-day03`.

| | |
|---|---|
| Dùng để làm gì | Nguồn cho công cụ của bản chạy thử (tra câu ôn tập, tra đoạn bài giảng có mốc giây) · nhãn đúng `doan_dung` để chấm `chi_dung_doan`, `trich_dung_bai` |
| Từ đâu | Nhóm tự dựng từ trang pre-class bằng tài khoản học viên của mình: đề câu ôn tập, các lựa chọn, đáp án, lời giải đang hiện; **đoạn trích ngắn** lời giảng quanh ý liên quan kèm mã video + khoảng giây |
| Câu đưa vào | Day05: `d05-on-cot-canvas`, `d05-on-nguoi-duyet-cho-co`, `d05-on-khong-doi-code`, `d05-on-tin-hieu-ngam` · Day03: `d03-on-tong-5-diem`, `d03-on-buoc-quan-sat` (6/10 câu khó ở `data-mining.md` Đ7). Câu Day08 (`d08-on-chi-phi-token`) cố ý **không** đưa vào để thử nhánh "không có trong bài" |
| Xử lý những bước gì | Mỗi đoạn trích ≤ ~5 câu; cắt theo mốc giây trong video → `data/lessons/segments.json`; câu ôn tập → `data/lessons/questions.json`. **Nhãn `doan_dung`** (mã video + khoảng giây giảng đúng ý của câu) do người dựng gán, người thứ hai kiểm lại, để ở `eval/labels.csv` — **công cụ của bản chạy thử không đọc file nhãn**; gán **trước lượt 1, không sửa sau khi đã chạy** |
| Số dòng / số đoạn | 6 câu ôn tập (6 thật) · 7 đoạn (3 Day03, 4 Day05, 0 giả) · 6 nhãn — số mới nhất: `python eval/check_data.py` |
| Phiên bản / ngày lấy | Day03 lấy 27/11/2026, Day05 lấy 28/11/2026 trên preclass-online.com bằng tài khoản học viên; mã video theo data (`dNN-r2-v0N` = bài giảng thứ N của ngày, không tính mini lab); ảnh từng câu / slide ở `evidence/screenshots/` |
| Nhãn | thật (trích từ tài liệu khoá, chỉ đoạn ngắn) |
| Giới hạn | Chỉ 2 ngày học, 6 câu; người dựng tự chọn đoạn → có thể thiên về đoạn dễ tìm; kho chỉ 7 đoạn nên việc tra đoạn dễ hơn thực tế (cả ngày có 6 video × 3–5 phút); vị trí đoạn Day05 gợi ý từ Snoop → có thể kéo nhãn về phía đoạn Snoop hay chỉ; nhãn do một người gán, người thứ hai kiểm (khớp / không khớp), chưa đo độ khớp khi hai người gán độc lập |
