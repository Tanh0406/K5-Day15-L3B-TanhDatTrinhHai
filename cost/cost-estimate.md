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
- **Giá** ≥2 mức model (bảng giá BTC `further-reading/model-prices.md`, BTC tra 25/11/2026): Claude Haiku 5.5 — vào $0,10 / ra $0,50 mỗi 1M token (tầng Nhỏ) · Claude Sonnet 5.5 — vào $2,00 / ra $10,00 (tầng Lớn) · link https://platform.claude.com/docs/en/about-claude/pricing. *(Thêm giá model dùng để đo nếu khác hai model này.)*
- **Tỉ lệ đạt** dùng để tính: __/__ (__%) — lượt `run-__` (lượt 2)
- Đo token trên model __, tính giá model __ và __

## 2. Kết quả mô phỏng

Lượt mô phỏng: `cost/simulate-__.csv` · run ID __ · __ phiên · seed __

*(dán bảng từ `cost/simulate-N-summary.md`)*

| Model | Chi phí / phiên | Chi phí / task thành công | / tháng — thấp | / tháng — cơ sở | / tháng — cao | / người / tháng (cơ sở) |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |

Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt — **không coi như đạt 100%**.

## 3. So với impact

- Impact / người / tháng (`spec.md` §2): __
- Chi phí / người / tháng (cơ sở, model __): __
- **Kết luận một dòng — đáng làm không:** __

## 4. *(Muốn sâu hơn, không bắt buộc)*

- Bảng độ nhạy: model rẻ hơn · cache · cắt ngữ cảnh · giới hạn bước — mỗi cần gạt đổi chi phí bao nhiêu
- Chi phí ngoài model: hosting, lưu trữ, giờ công người duyệt
- Quy mô nào thì bài toán còn đáng làm
