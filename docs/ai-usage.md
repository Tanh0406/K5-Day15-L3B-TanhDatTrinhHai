# Khai báo dùng AI

> Luật của đề: dùng AI để làm bài thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai thiếu không bị trừ; giấu mới bị.
> Mỗi người tự điền / sửa dòng phần mình. Cột "Người kiểm / sửa gì" chỉ ghi việc **đã làm thật**; chưa làm thì để `__`.

| Việc | Công cụ AI | AI làm gì | Người kiểm / sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Đào data (script đếm) | Claude Code | Đọc từ điển cột, viết `evidence/count.py`, đề xuất cách đếm và mẫu số, chỉ ra khoá `moc_trich_dan` chỉ có từ 13/11 | Script chạy trên máy Đạt (qua Claude Code), số ghi `data-mining.md`; Tuấn Anh đọc lại và chỉ ra kết luận giả thuyết 1 viết sai → sửa (`4ab6bdc`). Chưa đối chiếu tay từng dòng ví dụ với `answers.csv` | Vũ Tuấn Đạt |
| Chọn lát cắt | Claude Code (bên Đạt và bên Tanh) | Quét thăm dò data, so 3 hướng, phát hiện trợ giảng hiện tại đã trích mốc giây (373/604) và `co_feedback` = 100% | Nhóm quyết đổi lát cắt; Tanh vào pre-class kiểm màn hình thật (ảnh `evidence/screenshots/`) | Tuấn Anh, Đạt |
| Metric + chuẩn "đạt" | Claude Code | Soạn 4 metric, chuẩn "đạt" §7 | Đạt cùng Tuấn Anh đọc và chốt chuẩn "đạt" (≥75% + 100% `tu_choi` + 100% `bao_khong_ro`) trước CP2 19:30 27/11 | Vũ Tuấn Đạt |
| Viết câu thử (benchmark) | Claude Code | Soạn input theo luồng nút hỏi; mã câu + lựa chọn sai lấy từ data thật (17/23 câu, `source = data_that`); câu tấn công `tu_viet` | Mỗi câu có `source`. Đạt chưa tự đọc soát từng câu thử; kiểm gián tiếp qua 2 lượt chạy (Tuấn Anh chấm tay đủ 23 câu mỗi lượt) | Vũ Tuấn Đạt |
| Code bản chạy thử | Claude Code | Viết `codebase/tools.py`, `agent.py`, nhánh gọi model trong `ai.py` (theo `docs/connect-model.md`); thử chỗ chặn bằng model giả | Đạt đọc hiểu luồng, giải thích được bước chặn: đoạn model chọn phải nằm trong các đoạn đã tra, mốc giây nằm trong đoạn, câu trích có nguyên văn trong đoạn; sai một điều → "bài không nói rõ" + nháp TA | Vũ Tuấn Đạt |
| Prompt / thiết kế lời gọi model | Claude Code | Viết `SYSTEM` trong `agent.py`: model chỉ trả JSON, code tự ghép câu trả lời | Đạt hiểu vì sao model không viết câu cuối (không thể nói "đã cộng điểm", "đã gửi TA"); câu trả lời bỏ chữ cái đáp án sau khi thấy có thể bị moi đáp án | Vũ Tuấn Đạt |
| Script chấm metric code | Claude Code | Viết `eval/grade_code.py`, thử trên 23 câu với model giả | Kết quả chỉ là gợi ý; cột `pass` do người điền sau khi đọc output | Vũ Tuấn Đạt |
| Persona chi phí | Claude Code | Đếm số ngày làm ôn tập / lượt sai (Đ10, Đ11) → `cost/personas.yaml` | Số tái lập bằng `evidence/count.py`; Đạt chưa đối chiếu tay | Vũ Tuấn Đạt |
| Rà câu hỏi phỏng vấn | Claude Code | Gợi ý 2 câu hỏi theo chuyện đã xảy ra, tránh câu dẫn dắt | Người hỏi tự hỏi, tự ghi; AI không viết lời người được phỏng vấn | Tuấn Anh, Đạt |
| Dữ liệu bài Day03 (`data/lessons/`, nhãn) | Claude Code | Chép chữ từ ảnh chụp câu ôn tập, slide, phụ đề CC sang `questions.json`, `segments.json`; đề xuất khoảng giây | Đạt tự vào pre-class, chụp câu + slide + phụ đề, tự xem video chốt khoảng giây (25–50, 50–80, 20–50); Tanh xem video kiểm chéo 2 nhãn | Vũ Tuấn Đạt |
| Dữ liệu bài Day05 (`data/lessons/`, nhãn) | Claude Code (bên Tanh) | Chép chữ từ ảnh; vị trí đoạn gợi ý từ Snoop | Tanh xem video xác nhận; Đạt xem video kiểm chéo 4 nhãn, khớp | Trần Tuấn Anh |
| Nối model thật (Gemini) + tự gửi lại khi 429/503 | Claude Code | Chọn `gemini-3.1-flash-lite` theo bảng giá BTC, viết retry trong `ai.py`, thử bằng server giả | Đạt tạo key, tự dán vào `.env` (không đưa key cho AI); chạy `eval --try` thấy token > 0 | Vũ Tuấn Đạt |
| Chạy lượt 1, chấm code, đọc lỗi | Claude Code | Chạy `run.py eval`, `grade_code.py`; đọc 23 output, gom nhóm lỗi nháp (`eval/report.md` §2) | Cột `pass` do người chấm tay (Tanh) | Vũ Tuấn Đạt |
| Cải tiến lượt 2 | Claude Code | Sửa prompt + dòng đầu câu trả lời trong `agent.py` để giải thích bám đúng lựa chọn sai; thử `--try 4` | Đạt đọc output lượt 2: B02 đã bám đúng lựa chọn B, B15 tệ đi (gán số 400 của đề cho bài giảng); Tuấn Anh chấm tay xác nhận | Vũ Tuấn Đạt |
| Đường cơ sở Snoop (`evidence/snoop-baseline.md`) | Claude Code | Đếm câu trả lời có mốc theo kênh hỏi trong data; viết file từ quan sát người thử | Tanh, Đạt tự thử Snoop trên pre-class (trong video / màn ôn tập), chụp ảnh; AI không viết thay kết quả thử | Vũ Tuấn Đạt, Trần Tuấn Anh |
| Spec, sơ đồ | Claude Code (bên Tanh) | __ | __ | Trần Tuấn Anh |
| Slide, văn bản | __ | __ | __ | __ |
| Chấm cột `pass` | Cột `pass` chính (`run-1`, `run-2`): người chấm Trần Tuấn Anh quyết định · Bản chấm thứ hai 5 câu (`eval/cham-doc-lap-run-1.csv`): **AI đề xuất** | AI đề xuất điểm + lý do cho 5 câu B03, B08, B10, B14, B22 | Nguyễn Trung Hải duyệt — file ghi "chờ Hải duyệt" tại 18:35 28/11 | Trần Tuấn Anh, Nguyễn Trung Hải |
| Sinh data `synthetic` | không dùng — `data/lessons/` đã thay hết bằng trích đoạn thật trước lượt 1 (6 câu, 7 đoạn, `eval/check_data.py`) | — | — | — |

**Không dùng AI để:** tạo người được phỏng vấn, trích dẫn, câu trả lời khảo sát; sửa kết quả các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
