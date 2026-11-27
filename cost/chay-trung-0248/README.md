# Lần chạy mô phỏng trùng — `simulate-1@20261128-024816`

**Không phải bản nộp.** Bản nộp là `cost/simulate-1.csv` (run ID `simulate-1@20261128-024113`), số dùng ở `cost/cost-estimate.md` và slide trang 6.

**Chuyện gì xảy ra (28/11):** 02:41 chạy `python run.py simulate --rate-from eval/run-2.csv --wait 4` trong nền. Cửa sổ VS Code bị tải lại, công cụ báo lệnh đã dừng nên 02:48 chạy lại đúng lệnh đó. Thật ra lần 1 vẫn chạy và xong lúc 03:00 (đã commit `5148dc1`). Lần 2 xong lúc 03:10; vì lúc bắt đầu chưa có `simulate-1` nên khung cũng đặt tên `simulate-1` và **ghi đè** 3 file của lần 1. Nhóm khôi phục lần 1 từ git (không sửa nội dung) và để nguyên 3 file của lần 2 ở thư mục này — chép nguyên, không sửa chữ nào.

**So sánh hai lần** (cùng code lượt 2, cùng seed 42, cùng `gemini-3.1-flash-lite`, cùng tỉ lệ đạt 96%):

| | Lần 1 (bản nộp) | Lần 2 (thư mục này) |
|---|---:|---:|
| Chi phí / phiên | $0,0011 | $0,0011 |
| Chi phí / task thành công | $0,0012 | $0,0012 |
| / tháng — 77 · 218 · 436 người | $0,24 · $0,67 · $1,34 | $0,23 · $0,66 · $1,32 |
| / người / tháng (cơ sở) | $0,0031 | $0,0030 |
| Phiên lỗi (timeout API) | 1/50 | 2/50 |

→ Chạy lại cùng seed cho chi phí lệch dưới 2% (token ra mỗi lần model trả lời một khác). Phiên lỗi đều là `TimeoutError` khi gọi Gemini — `codebase/ai.py` chưa gửi lại khi hết thời gian chờ (`cost/cost-estimate.md` mục 2).
