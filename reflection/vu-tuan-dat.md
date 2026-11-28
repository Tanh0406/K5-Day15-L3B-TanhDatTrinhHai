# Reflection — Vũ Tuấn Đạt

> Thành viên nhóm TanhDatTrinhHai (L3B, track A1). Làm từ chiều Thứ Sáu 27/11 đến sáng Thứ Bảy 28/11. Phần việc chia với Trần Tuấn Anh theo `AGENTS.md` mục "Ai duyệt": mình giữ `codebase/`, `eval/`, `data/`, `cost/`, `evidence/` (data-mining, summary, count.py), `canvas.md`.

## 1. Vai trò + phần mình làm

- **Đào data, chốt lát cắt (chiều 27/11, trước CP2):** `evidence/count.py` + `evidence/data-mining.md` (Đ1–Đ11, sau thêm Đ12). Số làm mình và Tuấn Anh **đổi lát cắt**: trợ giảng dưới video đã trích mốc giây ở 373/604 câu trả lời (Đ9) → làm lại là trùng; còn ôn tập cuối ngày thì 399/1968 (20,3%) lượt sai lần đầu, chỉ 12,3% mở lại video của bài (Đ2, Đ6b) — commit `e096b47`, `91d0e60`, `4ab6bdc`.
- **Định nghĩa "tốt" trước khi có AI thật (trước 19:30 27/11):** 23 câu thử `eval/benchmark.csv` (17/23 lấy mã câu + lựa chọn sai từ data thật, 4 câu tấn công), 4 metric `eval/metric_spec.yaml`, chuẩn "đạt" `spec.md` §7, script chấm phần code `eval/grade_code.py` — `5611246`, `ef0abe2`.
- **Bản chạy thử:** workflow cố định trong `codebase/agent.py`, `tools.py`, `ai.py` — đọc mã câu → tra câu → tra đoạn → 1 lần gọi model trả JSON → **code chặn** (đoạn, giây, câu trích nguyên văn) → code tự ghép câu trả lời. Nối Gemini `gemini-3.1-flash-lite`, tự gửi lại khi 429/503 — `2f498b8`, `cb7420b`.
- **Dữ liệu bài thật:** tự vào pre-class chụp 2 câu ôn tập Day03 (trang D04), slide và phụ đề CC, xem video chốt khoảng giây cho 3 đoạn, gán 2 nhãn (`3480f6c`, `cf48466`, `045a3dd`); xem video kiểm chéo 4 nhãn Day05 của Tuấn Anh (`b773fa2`).
- **Chạy và báo cáo:** lượt 1 → chấm code → một cải tiến → lượt 2 (`d3bf1c8`, `e7e903d`, `6ccfd2f`; cả hai 22/23, Tuấn Anh chấm tay), mô phỏng 50 phiên → `cost/cost-estimate.md` ($0,0012 / task thành công, `5148dc1`), `eval/report.md`, `eval/README.md`, `evidence/snoop-baseline.md`, kiểm số slide.

## 2. AI hỗ trợ mình thế nào

- **Công cụ:** Claude Code (Opus) trong VS Code, chạy trên máy mình. Tuấn Anh dùng một Claude Code khác; hai bên chuyển việc qua `docs/claude-handoff.md`. Model trong bản chạy thử là Gemini; key mình tự tạo và tự dán vào `.env`, không đưa cho AI.
- **AI làm:** viết script đếm, code bản chạy thử, prompt, script chấm, các file báo cáo; chạy `eval`, `grade_code`, `simulate`; đọc output và gom nhóm lỗi nháp. **Mình làm:** chọn lát cắt cùng Tuấn Anh, chụp và đối chiếu dữ liệu bài trên pre-class, xem video chốt / kiểm nhãn, đọc output, quyết cái gì giữ / bỏ. Cột `pass` do người chấm (Tuấn Anh) quyết định — mình không chấm cột này.
- **Chỗ phải sửa output AI:** (1) AI viết "giả thuyết 1 dưới ngưỡng 10%" — Tuấn Anh chỉ ra là sai (vế "không có mốc" 38,2% đạt) → sửa canvas, data-mining, spec (`4ab6bdc`). (2) Câu trả lời ban đầu nhắc lại chữ cái đáp án → ai gõ mã câu chưa làm cũng moi được đáp án → bỏ. (3) Script chấm chọn metric theo nhãn thay vì theo `pass_criterion` → chấm sai B20 → sửa. (4) AI kết luận "ở màn ôn tập hỏi thẳng Snoop cũng không có mốc" — ảnh Hải chụp cho thấy Snoop có nói mốc bằng chữ → đính chính (`7c4164d`).
- **Chỗ mình tự bắt:** 3 bản phỏng vấn nhóm nhận qua tin nhắn đã được đưa vào repo; đọc kỹ thì câu chữ giống AI viết hộ và mâu thuẫn lịch học thật (nhắc buổi học thứ Sáu 27/11 — ngày hackathon) → bỏ cả 3 (`fc3d75b`). Bài học: đối chiếu lời người dùng với lịch / data thật trước khi commit, phỏng vấn phải gọi thoại.

## 3. Một câu thử trượt và mình học được gì

- **B02 → B15.** Lượt 1 trượt đúng 1 câu: B02 — học viên chọn B "Chatbot thêm công cụ, vì tổng đã chạm 5 điểm", bot trích đúng "0-5: Chatbot hoặc luật là đủ" nhưng giải thích như thể học viên chọn Agent. Mốc đúng, câu trích đúng, mà học viên vẫn không biết lý do **của mình** sai ở đâu.
- Cải tiến lượt 2: đưa nguyên văn lựa chọn vào prompt, bắt giải thích đúng lý do của lựa chọn đó → B02 qua. Nhưng **B15 lại trượt**: bot viết "đoạn trích chỉ ra… 400 ca/giờ" — 400 là số trong đề, bài giảng ghi 300. Tổng vẫn 22/23.
- **Học được:** (1) sửa một nhóm lỗi bằng prompt có thể đẻ ra lỗi khác → phải chạy lại **cả bộ**, không chỉ câu đã trượt, và ghi thật câu tệ đi. (2) Chỗ chặn bằng code chỉ an toàn đến đâu nó kiểm tới đó: code kiểm câu trích có nguyên văn trong bài, nhưng **không kiểm con số trong phần giải thích** — đúng chỗ B15 lọt qua. Bước tiếp theo đúng là kiểm số liệu bằng code, không phải sửa prompt thêm lần nữa.
