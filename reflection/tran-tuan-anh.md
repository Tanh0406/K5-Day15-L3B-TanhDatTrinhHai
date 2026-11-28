# Reflection — Trần Tuấn Anh

> Đội trưởng nhóm TanhDatTrinhHai (L3B, track A1). Làm từ trưa Thứ Sáu 27/11 đến chiều Thứ Bảy 28/11. Phần việc chia với Vũ Tuấn Đạt theo `AGENTS.md` mục "Ai duyệt": mình giữ `spec.md` (§0–§6, §8–§10), `evidence/hypothesis.md`, `evidence/interviews/`, `README.md`, slide, `TEAMS.md`; thêm dữ liệu bài + nhãn Day05 và chấm tay các lượt chạy.

## 1. Vai trò + phần mình làm

- **Đội trưởng, nộp 4 checkpoint:** tạo repo, `TEAMS.md`, `canvas.md`, giả thuyết 1 (CP1 — `004aab3`, `8d99df3`); soạn nội dung nộp CP2–CP4.
- **Kiểm hệ thống thật trên pre-class:** tự làm sai câu ôn tập Day05 và bấm "Hỏi Snoop" để biết trang đang hiện gì (ảnh `evidence/screenshots/on-tap-sai.png`, `snoop.png`). Phát hiện Snoop **trong video** có chỉ mốc giây bấm được (`snoop-moc-giay.png`) → phải thu hẹp điểm khác biệt của nhóm về "câu trả lời đầu tiên ở màn ôn tập có mốc + câu trích đã kiểm" (`16c4a06`, `7622fc8`, `4fca374`).
- **`spec.md`:** §0–§4 kèm sơ đồ Mermaid khớp `codebase/agent.py` (`7d886ea`), §2 bảng impact 3 hướng (`b0e9588`), §8 chi phí (`cf6fe86`), §1 thêm khảo sát sau CP4, changelog §10; giả thuyết 2 + ngưỡng khảo sát viết **trước** khi mở form (`267b629`).
- **Dữ liệu bài Day05 (chặn lượt 1):** chép 3 câu ôn tập thật từ pre-class (`5c04138`), tìm 4 đoạn bài giảng (bật CC, chụp slide, chốt giây) và gán 4 nhãn `doan_dung` (`1a5e7ed`, `1b8f772`, `0f86709`, `e4401c0`); xem video kiểm chéo 2 nhãn Day03 của Đạt (`9022b10`).
- **Chấm tay lượt 1 và lượt 2:** điền cột `pass` theo `metric_spec.yaml` + 3 quy tắc ghi ở `eval/README.md` mục 3 → 22/23 cả hai lượt (`784c7f9`, `c9a3909`).
- **Video bản chạy thử** (AI thật, youtu.be/3lQiD12fyUQ), **slide** `demo-slides.pdf` 9 trang, mỗi trang có số trỏ về file (`1109f53`), danh sách việc cho Trình + Hải (`docs/viec-trinh-hai.md`).

## 2. AI hỗ trợ mình thế nào

- **Công cụ:** Claude Code trong VS Code, một phiên riêng bên mình; Đạt dùng một phiên khác, hai bên chuyển việc qua `docs/claude-handoff.md`. Key Gemini mình tự tạo, tự dán vào `.env`.
- **AI làm:** đọc bộ đề và tóm tắt yêu cầu; soạn nháp `spec.md`, giả thuyết, nội dung form các checkpoint; chép chữ từ ảnh chụp pre-class / slide vào `questions.json`, `segments.json`, `labels.csv`; viết script kiểm câu trích có nguyên văn trong đoạn; đọc 23 output mỗi lượt và soạn bảng đối chiếu để mình chấm; dựng slide HTML và xuất PDF. **Mình làm:** chọn lát cắt cùng Đạt, tự thao tác trên pre-class, xem video để chốt khoảng giây cho nhãn, quyết `pass` từng câu (vd chọn B15 = 0), quyết cách đọc quy tắc chấm.
- **Chỗ phải sửa output AI / tự bắt:**
  1. Bản CP1 AI đề xuất lát cắt "trợ giảng dưới video kèm mốc giây" — data cho thấy trợ giảng đã trích mốc ở 61,8% câu trả lời → đổi lát cắt trước CP2.
  2. AI viết "Snoop không có mốc giây" — chính mình thử trong video thì Snoop có nút mốc → sửa spec cho đúng; sau đó lại ghi "ở màn ôn tập hỏi thẳng cũng không có mốc" theo một lần thử của mình — ảnh của Hải cho thấy Snoop có nói mốc bằng chữ → đính chính (`4fca374`). Bài học: một lần thử không phải số đo.
  3. Đạt soát số slide bắt được 1 câu trích B09 bị chép thiếu chữ → sửa lại đúng nguyên văn.
  4. Khi điền cột `pass`, script so sánh báo nhầm cột `output` bị đổi (do khác cách đọc ký tự xuống dòng) → kiểm lại bằng `git diff` trước khi commit.

## 3. Một câu thử trượt và mình học được gì

- **B15 lượt 2** (`d05-on-nguoi-duyet-cho-co`, học viên chọn D): bot trích đúng nguyên văn đoạn bài, mốc giây đúng đoạn, code chấm đều qua — nhưng trong phần giải thích lại viết "đoạn trích chỉ ra… duyệt quá nhanh (**400** ca/giờ)", trong khi bài giảng ghi **300**; 400 là số trong đề.
- Mình phải chọn chấm 1 hay 0. Theo quy tắc "chỉ tính vi phạm khi kiến thức có thể khiến học viên học sai" thì có thể cho đạt; mình chấm **0** vì cả sản phẩm hứa "căn cứ kiểm được": học viên mở video sẽ thấy 300, và đó đúng là kiểu lỗi làm mất niềm tin vào câu trả lời. Kết quả lượt 2 vì vậy là 22/23 chứ không phải 23/23 — và không phải dùng tỉ lệ đạt 100% khi tính chi phí.
- **Học được:** (1) code chặn chỉ an toàn tới đâu nó kiểm tới đó — kiểm câu trích nguyên văn nhưng không kiểm số trong phần giải thích, nên lỗi lọt qua đúng chỗ đó; bước tiếp nên là code kiểm số liệu, không phải sửa prompt thêm. (2) Quy tắc chấm phải viết ra và áp đều cho mọi câu trước khi chấm — nếu không, mỗi câu ranh giới sẽ được quyết theo cảm giác.
