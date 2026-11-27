# Chi phí khi dùng thật

> Điền ở guide bước 4.2, nộp ở CP4 14:30 Thứ Bảy 28/11. Ôn lại: ngày 13, ngày 1, ngày 14 · lab ngày 13, lab ngày 14. Chấm ở rubric R6.
> Số **không điền tay**: điền `cost/personas.yaml` → `python run.py simulate` → chép bảng trong `cost/simulate-N-summary.md` vào đây.
> Lúc build dùng gói miễn phí vẫn tính theo **giá gói trả phí** — đây là chi phí cho lúc đưa vào dùng thật.

## 1. Đầu vào

- **Persona** (`cost/personas.yaml`) — một phiên = một ngày học viên làm ôn tập cuối ngày, một lượt hỏi = một câu sai rồi hỏi trợ lý (giả định *(tự ước tính)*: hỏi ở mọi câu sai → cận trên):

  | Persona | Tỉ lệ | Phiên / người / tháng | Lượt hỏi / phiên | Nguồn |
  |---|---|---|---|---|
  | `on_tap_1_ngay` | 54,5% (42/77) | 1,5 | 3 | `evidence/count.py` Đ11 |
  | `on_tap_vai_ngay` | 36,4% (28/77) | 3,2 | 2 | `evidence/count.py` Đ11 |
  | `on_tap_deu` | 9,1% (7/77) | 9,6 | 3 | `evidence/count.py` Đ11 |

- **Số người dùng thật** 3 kịch bản: thấp **77** · cơ sở **218** · cao **436**. Nguồn: thấp = học viên đã làm ôn tập 05–25/11 (Đ1); cơ sở = 50% của 436 học viên có hoạt động *(tự ước tính)*; cao = toàn bộ 436 học viên có hoạt động *(tự ước tính, trần trên)*.
- **Giá** 4 model, 2 hãng, tầng Nhỏ và Lớn (bảng giá BTC `further-reading/model-prices.md`, BTC tra 25/11/2026; USD / 1M token, giá ra gồm token suy nghĩ):
  - `gemini-3.1-flash-lite` — vào $0,25 / ra $1,50 (tầng Nhỏ) — **model nhóm dùng để đo** · https://ai.google.dev/gemini-api/docs/pricing
  - `gemini-4-hydrogen` — vào $1,50 / ra $7,50 (tầng Lớn) · cùng link
  - Claude Haiku 5.5 — vào $0,10 / ra $0,50 (tầng Nhỏ) · https://platform.claude.com/docs/en/about-claude/pricing
  - Claude Sonnet 5.5 — vào $2,00 / ra $10,00 (tầng Lớn) · cùng link
- **Tỉ lệ đạt** dùng để tính: **22/23 (96%)** — lượt `run-2@20261128-022131` (lượt 2, cùng model, chấm tay Trần Tuấn Anh), truyền vào bằng `--rate-from eval/run-2.csv`. Không dùng 100%.
- Đo token trên model `gemini-3.1-flash-lite`, tính giá cả 4 model trên. Hai model Claude dùng bộ tách token khác → số token thật có thể lệch (Claude 4.7 trở về sau ra khoảng +30% token, theo bảng giá BTC); số Claude chỉ để so mức.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-1.csv` · run ID `simulate-1@20261128-024113` · **50 phiên** (49 chạy xong, 1 lỗi — dưới) · seed 42 · chạy thật qua bản chạy thử lượt 2 (`codebase/agent.py` sau cải tiến), token đọc từ trace `traces/simulate-1.jsonl`. Bảng chép nguyên từ `cost/simulate-1-summary.md`.

| Persona | Số phiên | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| `on_tap_1_ngay` | 24 | 3 | 3.109 | 351 | 2,2 | 5,5 |
| `on_tap_vai_ngay` | 18 | 2 | 2.144 | 232 | 1,5 | 3,8 |
| `on_tap_deu` | 7 | 3 | 2.672 | 300 | 1,9 | 5,3 |

| Model | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | / tháng — thấp (77) | / tháng — cơ sở (218) | / tháng — cao (436) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`gemini-3.1-flash-lite`** (đo thật) | $0,0011 | **$0,0012** | $0,00045 | $0,24 | **$0,67** | $1,34 | **$0,0031** |
| `gemini-4-hydrogen` | $0,0063 | $0,0066 | $0,0025 | $1,32 | $3,75 | $7,50 | $0,0172 |
| `claude-haiku-5-5` | $0,00042 | $0,00044 | $0,00017 | $0,09 | $0,25 | $0,50 | $0,0011 |
| `claude-sonnet-5-5` | $0,0084 | $0,0088 | $0,0033 | $1,77 | $5,00 | $10,00 | $0,0229 |

- "Task thành công" = một phiên ôn tập mà các câu trả lời đạt chuẩn; "câu hỏi đạt" = một lượt hỏi đạt (chi phí / phiên ÷ 2,6 lượt / phiên ÷ 96%).
- **Phiên lỗi 1/50** (`on_tap_vai_ngay`, lượt 1): `TimeoutError: The read operation timed out` — Gemini không trả lời trong 60 giây. `codebase/ai.py` chỉ tự gửi lại khi HTTP 429 / 500 / 503 (gặp 3 lần 503 trong lượt này, đều qua), **chưa** gửi lại khi hết thời gian chờ. Không chạy lại để che; ở bản dùng thật cần thêm gửi lại khi timeout và báo học viên "thử lại sau" thay vì im lặng.
- **Chạy trùng lần 2** (do tải lại cửa sổ, không cố ý): `simulate-1@20261128-024816` cho $0,0012 / task thành công, $0,66 / tháng cơ sở, 2/50 phiên lỗi timeout — lệch dưới 2% so với bản nộp. Để nguyên ở `cost/chay-trung-0248/` (có README), không dùng làm số nộp.
- Hai model Claude: token đo trên Gemini, chỉ đổi giá — số thật có thể lệch (bộ tách token khác).

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt — **không coi như đạt 100%**.

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): **8,7 lượt sai không có đường quay lại đúng đoạn bài** (Đ10); quy ra thời gian ≈ 8,7 × ~3 phút ≈ **26 phút tự tìm lại đoạn giảng / người / tháng** *(3 phút: tự ước tính — thay bằng khảo sát / phỏng vấn)*
- Chi phí / người / tháng (cơ sở, model `gemini-3.1-flash-lite`): **$0,0031** (≈ 80 đồng *(tỉ giá ~26.000 đ/USD, tự ước tính)*) · cả khoá kịch bản cơ sở 218 người: **$0,67 / tháng**; kịch bản cao 436 người: $1,34 / tháng. Đổi sang model tầng Lớn đắt nhất trong bảng (`claude-sonnet-5-5`) vẫn chỉ $10 / tháng cho 436 người.
- **Kết luận một dòng — đáng làm không:** **Đáng làm về chi phí** — khoảng $0,003 / người / tháng để mỗi lượt sai (8,7 lượt / người / tháng) có ngay mốc giây + câu trích, so với ~26 phút tự tìm lại đoạn giảng *(tự ước tính)*; chi phí model không phải là rào cản. Rào cản thật là **độ đúng** (lượt 2: 1 câu gán số của đề cho bài giảng — `eval/report.md` §4) và **dựng kho đoạn bài cho cả 20 ngày** — đó mới là chi phí chính (giờ công người, chưa tính ở đây).

## 4. *(Muốn sâu hơn, không bắt buộc)*

- Bảng độ nhạy: model rẻ hơn · cache · cắt ngữ cảnh · giới hạn bước — mỗi cần gạt đổi chi phí bao nhiêu
- Chi phí ngoài model: hosting, lưu trữ, giờ công người duyệt — **chưa tính**. Lớn nhất có lẽ là giờ công dựng + kiểm nhãn đoạn bài: nhóm mất khoảng 2–3 giờ cho 7 đoạn / 6 câu của 2 ngày *(tự ước tính từ đêm 27–28/11)*; nháp yêu cầu TA (B05, B19, câu không chắc) cũng cần TA đọc.
- Quy mô nào thì bài toán còn đáng làm
