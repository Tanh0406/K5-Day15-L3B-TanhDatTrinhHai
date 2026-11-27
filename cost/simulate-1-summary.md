# Tóm tắt mô phỏng simulate-1@20261128-024113

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| on_tap_1_ngay | 24 | 3 | 3109 | 351 | 2.2 | 5.5 |
| on_tap_vai_ngay | 18 | 2 | 2144 | 232 | 1.5 | 3.8 |
| on_tap_deu | 7 | 3 | 2672 | 300 | 1.9 | 5.3 |

Tỉ lệ đạt dùng để tính: 22/23 (96%) — lượt run-2@20261128-022131

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (77 người) | Chi phí / tháng — cơ sở (218 người) | Chi phí / tháng — cao (436 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gemini-3.1-flash-lite (vào 0.25 · ra 1.5 $/1M) | $0.0011 | $0.0012 | $0.00045 | $0.2365 | $0.6694 | $1.34 | $0.0031 |
| gemini-4-hydrogen (vào 1.5 · ra 7.5 $/1M) | $0.0063 | $0.0066 | $0.0025 | $1.32 | $3.75 | $7.50 | $0.0172 |
| claude-haiku-5-5 (vào 0.1 · ra 0.5 $/1M) | $0.00042 | $0.00044 | $0.00017 | $0.0883 | $0.2499 | $0.4999 | $0.0011 |
| claude-sonnet-5-5 (vào 2.0 · ra 10.0 $/1M) | $0.0084 | $0.0088 | $0.0033 | $1.77 | $5.00 | $10.00 | $0.0229 |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (2.6) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gemini-3.1-flash-lite. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 1/50.
