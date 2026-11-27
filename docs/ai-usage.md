# Khai báo dùng AI

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.
> Mỗi người tự điền / sửa dòng phần mình. Cột "Người kiểm / sửa gì" chỉ ghi việc **đã làm thật**; chưa làm thì để `__`.

| Việc | Công cụ AI | AI làm gì | Người kiểm / sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Đào data (script đếm) | Claude Code | Đọc từ điển cột, viết `evidence/count.py`, đề xuất cách đếm và mẫu số, chỉ ra khoá `moc_trich_dan` chỉ có từ 13/11 | Đạt chạy lại script trên máy mình ra cùng số: __ · đối chiếu tay __ dòng ví dụ (A00515, A00653…) với `answers.csv`: __ | Vũ Tuấn Đạt |
| Chọn lát cắt | Claude Code (bên Đạt và bên Tanh) | Quét thăm dò data, so 3 hướng, phát hiện trợ giảng hiện tại đã trích mốc giây (373/604) và `co_feedback` = 100% | Nhóm quyết đổi lát cắt; Tanh vào pre-class kiểm màn hình thật (ảnh `evidence/screenshots/`) | Tuấn Anh, Đạt |
| Metric + chuẩn "đạt" | Claude Code | Soạn 4 metric, chuẩn "đạt" §7 | Đạt đọc, chốt ngưỡng 75% trước 19:30 27/11: __ | Vũ Tuấn Đạt |
| Viết câu thử (benchmark) | Claude Code | Soạn input theo luồng nút hỏi; mã câu + lựa chọn sai lấy từ data thật (17/23 câu, `source = data_that`); câu tấn công `tu_viet` | Mỗi câu có `source`; Đạt đọc lại 23 câu: __ | Vũ Tuấn Đạt |
| Code bản chạy thử | Claude Code | Viết `codebase/tools.py`, `agent.py`, nhánh gọi model trong `ai.py` (theo `docs/connect-model.md`); thử chỗ chặn bằng model giả | Đạt đọc hiểu luồng, giải thích được bước chặn: __ | Vũ Tuấn Đạt |
| Prompt / thiết kế lời gọi model | Claude Code | Viết `SYSTEM` trong `agent.py`: model chỉ trả JSON, code tự ghép câu trả lời | __ | Vũ Tuấn Đạt |
| Script chấm metric code | Claude Code | Viết `eval/grade_code.py`, thử trên 23 câu với model giả | Kết quả chỉ là gợi ý; cột `pass` do người điền sau khi đọc output | Vũ Tuấn Đạt |
| Persona chi phí | Claude Code | Đếm số ngày làm ôn tập / lượt sai (Đ10, Đ11) → `cost/personas.yaml` | __ | Vũ Tuấn Đạt |
| Rà câu hỏi phỏng vấn | Claude Code | Gợi ý 2 câu hỏi theo chuyện đã xảy ra, tránh câu dẫn dắt | Người hỏi tự hỏi, tự ghi; AI không viết lời người được phỏng vấn | Tuấn Anh, Đạt |
| Spec, sơ đồ | Claude Code (bên Tanh) | __ | __ | Trần Tuấn Anh |
| Slide, văn bản | __ | __ | __ | __ |
| Chấm cột `pass` bằng LLM | không dùng | — | — | — |
| Sinh data `synthetic` | không dùng (`data/lessons/` đang là dữ liệu giả để chạy khung, thay bằng trích đoạn thật trước lượt 1) | — | — | — |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
