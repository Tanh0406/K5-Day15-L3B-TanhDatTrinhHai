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
- **Tỉ lệ đạt** dùng để tính: __/__ (__%) — lượt `run-__` (lượt 2)
- Đo token trên model `gemini-3.1-flash-lite`, tính giá cả 4 model trên. Hai model Claude dùng bộ tách token khác → số token thật có thể lệch (Claude 4.7 trở về sau ra khoảng +30% token, theo bảng giá BTC); số Claude chỉ để so mức.

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-__.csv` · run ID __ · __ phiên · seed __

*(dán bảng từ `cost/simulate-N-summary.md`)*

| Model | Chi phí / phiên | Chi phí / task thành công | / tháng — thấp | / tháng — cơ sở | / tháng — cao | / người / tháng (cơ sở) |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt — **không coi như đạt 100%**.

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): **8,7 lượt sai không có đường quay lại đúng đoạn bài** (Đ10); quy ra thời gian ≈ 8,7 × ~3 phút ≈ **26 phút tự tìm lại đoạn giảng / người / tháng** *(3 phút: tự ước tính — thay bằng khảo sát / phỏng vấn)*
- Chi phí / người / tháng (cơ sở, model `gemini-3.1-flash-lite`): __ *(chờ `simulate` 50 phiên sau lượt 2; bản thử 10 phiên `simulate --try` ra ≈ $0,0027 / người / tháng — không phải số nộp)*
- **Kết luận một dòng — đáng làm không:** __

## 4. *(Muốn sâu hơn, không bắt buộc)*

- Bảng độ nhạy: model rẻ hơn · cache · cắt ngữ cảnh · giới hạn bước — mỗi cần gạt đổi chi phí bao nhiêu
- Chi phí ngoài model: hosting, lưu trữ, giờ công người duyệt
- Quy mô nào thì bài toán còn đáng làm
