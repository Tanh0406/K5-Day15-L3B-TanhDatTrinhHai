# TanhDatTrinhHai — Chỉ đúng đoạn bài giảng khi học viên sai câu ôn tập

**Lát cắt:** một học viên L3 · vừa sai một câu ôn tập cuối ngày trên pre-class (đã thấy đáp án) · AI quyết định ý bị hiểu sai có được giảng trong đoạn video nào không: có thì chỉ mốc giây, trích lời trong đoạn và giải thích vì sao lựa chọn sai; không có hoặc không chắc thì nói rõ và tạo yêu cầu chờ TA duyệt · học viên biết mình hiểu sai chỗ nào và mở đúng đoạn để xem lại.

Track A · EdTech (A1 — tối ưu một điểm trên trợ giảng pre-class). Thiết kế: [spec.md](spec.md) · bằng chứng: [evidence/summary.md](evidence/summary.md) · đánh giá: [eval/README.md](eval/README.md)

**Thành viên, lớp, track:** xem [TEAMS.md](TEAMS.md). **Điền TEAMS.md đúng format**: khi chấm và đánh giá, BTC quét file này để ghép điểm cho từng người.

*Lát cắt = phần nhỏ nhất làm xong được trong hackathon: một người dùng · một việc · một quyết định AI · một kết quả.*

---

## Nhóm làm gì, khung làm gì

| Nhóm quyết định và viết | Khung làm sẵn (không cần sửa) |
|---|---|
| Người dùng, pain, bằng chứng, impact (`evidence/`, `spec.md` §1–§2) | — |
| Hình dạng giải pháp, công cụ, prompt, luồng (`spec.md` §4, `codebase/agent.py`, `tools.py`, `ai.py`) | Ghi mọi lần gọi model / công cụ vào trace, cộng token (`codebase/tracing.py`) |
| Bộ câu thử, metric, chuẩn "đạt" (`eval/benchmark.csv`, `eval/metric_spec.yaml`, `spec.md` §7) | Kiểm đủ cột, đủ câu `kho` / `tu_choi`, đủ ≥1/3 câu từ người dùng / data thật (`run.py check`) |
| Chấm cột `pass` theo metric spec | Chạy cả bộ một lệnh, có run ID, model, token từng câu (`run.py eval`) · tính % đạt (`run.py score`) |
| Persona, số người dùng thật, giá model (`cost/personas.yaml`) | Sinh ~50 phiên, chạy thật qua bản chạy thử, tính chi phí / phiên, / task thành công, / tháng 3 kịch bản (`run.py simulate`) |

*Ví dụ track A (ví dụ cỡ, không phải lời giải):* nhóm viết công cụ `search_lesson` tra bài pre-class đã đánh mã đoạn, luồng "tra đoạn → model trả lời kèm mã đoạn, không có thì nói không có", metric "mọi khẳng định có mã đoạn đúng", persona "ôn dồn trước kiểm tra". Khung chạy 25 câu thử ra `run-1.csv`, nhóm chấm `pass`, `score` in % đạt; `simulate` chạy 50 phiên ra chi phí / task thành công cho hai model.

## Chạy trong 3 phút

Bộ khung cần **Python 3.10 trở lên** (Python 3.9 có sẵn trên macOS vẫn chạy được, chỉ in một dòng nhắc). **Không cần `pip install`.**

**Bước 1 — Mở cửa sổ lệnh ngay trong thư mục repo**

| Windows (PowerShell) | macOS |
|---|---|
| Mở thư mục repo bằng File Explorer → bấm vào thanh địa chỉ → gõ `powershell` → Enter | Mở **Terminal** (Cmd + Space, gõ "Terminal") → gõ `cd ` (có dấu cách) → kéo thả thư mục repo vào → Enter |

Gõ `dir` (Windows) hoặc `ls` (macOS / Linux): thấy `run.py` và `README.md` là đang đứng đúng chỗ.

**Bước 2 — Kiểm Python và chạy thử**

| Việc | Windows (PowerShell) | macOS / Linux |
|---|---|---|
| Kiểm Python | `python --version` (không được thì `py --version`) | `python3 --version` |
| Chạy bản chạy thử (chưa có `.env` → chế độ giả; có `.env` → gọi Gemini thật) | `python run.py` | `python3 run.py` |
| Kiểm bộ câu thử | `python run.py check` | `python3 run.py check` |
| Tạo file `.env` để nối model | `copy .env.example .env` | `cp .env.example .env` |

- Windows: gõ `python` mà mở Microsoft Store hoặc báo không có lệnh → dùng `py`. Chưa có Python: cài từ python.org, **tick "Add python.exe to PATH"**, mở lại PowerShell.
- macOS: báo `command not found: python` là bình thường → dùng `python3`.
- Chưa có `.env`: `python run.py` in ra "[câu trả lời giả — chưa nối model] …" là khung chạy đúng. **Gọi AI thật như nhóm đã chạy:** tạo `.env` gồm `MODEL_PROVIDER=gemini`, `MODEL_NAME=gemini-3.1-flash-lite`, `API_KEY=<key Gemini của bạn>` (lấy miễn phí ở aistudio.google.com), rồi `python run.py eval --try` → thấy "Nối model được". Chi tiết: [docs/connect-model.md](docs/connect-model.md).

Trong README này lệnh viết là `python …`; máy nhóm cần `python3` hay `py` thì gõ thay.

## Lệnh

| Lệnh | Làm gì |
|---|---|
| `python run.py` | Chạy bản chạy thử (gõ đầu vào, nhận kết quả, kèm số lần gọi model / token) |
| `python run.py check` | Kiểm `eval/benchmark.csv` (6 cột, số câu, `kho` / `tu_choi`, mã `source`, ô trống, dòng mẫu) `eval/metric_spec.yaml` (≥3 metric điền đủ) và `TEAMS.md` (đúng format để BTC quét). Chỉ cảnh báo, không sửa file |
| `python run.py eval --try` | **Thử nối model:** chạy 3 câu đầu (`--try 5` = 5 câu) → `eval/run-try.csv`. Thấy "Nối model được" là xong. Không tính là một lượt |
| `python run.py eval` | Chạy cả bộ qua `codebase/agent.py` → `eval/run-1.csv` (lần sau `run-2.csv`…) + `traces/run-1.jsonl`. Mỗi dòng có run ID, model, số lần gọi model / công cụ, token. Model còn giả → chỉ ghi `run-mock.csv`; mọi câu lỗi → `run-error.csv`; Ctrl+C → `run-stopped.csv` — đều **không** được đánh số |
| `python run.py eval --fake` | Thử riêng bộ chạy, không gọi agent → `eval/run-fake.csv` |
| `python run.py score eval/run-1.csv` | Sau khi điền cột `pass` (1 / 0): in % đạt tổng và theo `type`. Còn ô trống → "CHƯA CHẤM XONG", không in % |
| `python run.py simulate --try` | Thử mô phỏng chi phí 10 phiên (làm trước CP3) → `cost/simulate-try.csv` |
| `python run.py simulate` | Mô phỏng chi phí khi dùng thật theo `cost/personas.yaml` (≥50 phiên) → `cost/simulate-N.csv` + `cost/simulate-N-summary.md` |
| `python run.py simulate --rate-from eval/run-2.csv` | Như trên, lấy tỉ lệ đạt từ đúng lượt chỉ định. Không ghi thì khung lấy lượt `run-N` mới nhất đã chấm, cùng model, và ghi rõ đã lấy lượt nào trong bản tóm tắt |

Gói miễn phí báo hết lượt: thêm `--wait 4` sau `eval` hoặc `simulate` (nghỉ 4 giây giữa hai lượt gọi). Sửa CSV bằng Excel: *File → Save As → CSV UTF-8*; Google Sheets: *Tệp → Tải xuống → CSV*.

**Lượt có lỗi kỹ thuật** (cột `error` có chữ): không sửa tay file đó, chạy lại thành lượt mới và ghi vào bảng các lượt ở `eval/README.md`. Không xoá file lượt nào.

Nhóm dùng stack khác (Node, Streamlit, notebook…): sửa hàm `run_app()` trong `run.py` để `python run.py` vẫn chạy được bản chạy thử, và giữ `answer()` trong `codebase/agent.py` để `eval`, `simulate` chạy được.

## Bản chạy thử — viết ở đâu

| File | Viết gì | Bước guide |
|---|---|---|
| `codebase/agent.py` | `answer(text)` — workflow cố định ở `spec.md` §4: đọc mã câu + lựa chọn → tra câu → tra đoạn bài → **một** lời gọi model quyết định căn cứ → code kiểm → code ghép câu trả lời | 3.2 |
| `codebase/tools.py` | 3 công cụ: `get_review_question`, `search_lesson`, `create_ta_request` (chỉ tạo nháp, không gửi) | 2.2, 3.2 |
| `codebase/ai.py` | `call_model(system, user)` — chỗ duy nhất gọi model; có nhánh `openai`, `anthropic`, `gemini` (nhóm đo bằng `gemini-3.1-flash-lite`); tự gửi lại khi API trả 429 / 500 / 503. Chưa điền `.env` thì chạy **chế độ giả** | 3.3 |
| `eval/grade_code.py` | Chấm 2 metric code (`chi_dung_doan`, `bao_khong_ro`) cho một lượt: `python eval/grade_code.py eval/run-N.csv` | 4.1 |

- **Hiện trạng (28/11):** đã nối model thật (`gemini-3.1-flash-lite`), dữ liệu bài thật, chạy 2 lượt đủ 23 câu (`eval/run-1.csv`, `eval/run-2.csv`, đều 22/23) và mô phỏng 50 phiên (`cost/simulate-1.csv`). Kết quả + lỗi: [eval/report.md](eval/report.md); chi phí: [cost/cost-estimate.md](cost/cost-estimate.md).
- Bộ chạy gửi **nguyên ô `input`** của câu thử vào `answer(text)`. Dữ liệu nền (bài học, thông báo, lịch…) để trong `data/`, đọc qua công cụ.

## Phần nào thật, phần nào giả

*(cập nhật 28/11 sau CP4 — bản trước viết lúc chưa nối model, đã cũ)*

| Thành phần | Thật / Giả | Ghi chú |
|---|---|---|
| Lời gọi AI ở quyết định trung tâm (`call_model` trong `codebase/agent.py`: có căn cứ không, đoạn nào, giây nào, câu trích) | **Thật** | `gemini-3.1-flash-lite` (Google Gemini API). Token đọc từ `usageMetadata` của API, ghi trong `traces/run-1.jsonl`, `run-2.jsonl`, `simulate-1.jsonl`. Không có `.env` thì code tự về chế độ giả |
| Câu ôn tập (`data/lessons/questions.json`) | **Thật — 6/6** | Chép từ trang pre-class bằng tài khoản học viên (Day03 trang D04, Day05), ảnh ở `evidence/screenshots/`. Chỉ 2 ngày học, 6 câu |
| Đoạn lời giảng có mốc giây (`data/lessons/segments.json`) | **Thật — 7/7** | Chữ trên slide + phụ đề CC, mã video + khoảng giây; nhãn đoạn đúng 6/6 do người gán, người thứ hai xem video kiểm chéo (`eval/labels.csv`, `data/DATA_CARD.md`). Kho nhỏ (7 đoạn) nên tra đoạn dễ hơn thực tế |
| Bước chặn bằng code (mốc giây, câu trích, câu trả lời do code ghép) | **Thật** | `check_decision` trong `codebase/agent.py`; chạy thật 2 lượt: `chi_dung_doan` 14/14, `bao_khong_ro` 4/4 (`eval/grade-code-run-*.csv`). Chưa kiểm số liệu trong phần giải thích (B15) |
| Yêu cầu cho TA (`create_ta_request`) | **Giả** | Chỉ tạo bản nháp trong bộ nhớ phiên chạy, không có hàng chờ duyệt thật, không gửi gì đi |
| Nút "hỏi" sau câu sai | **Mô phỏng** | Bản chạy thử là dòng lệnh: gõ mã câu + lựa chọn (vd `Câu ôn tập d05-on-nguoi-duyet-cho-co · mình chọn: A · Vì sao mình chọn sai câu này?`); không nối vào trang pre-class. Mốc in dạng `[video@giây]`, chưa bấm được |
| Số liệu bằng chứng (`evidence/count.py`, khảo sát) | **Thật** | Đếm trên `data/preclass` BTC cấp (không nằm trong repo) · khảo sát 22 phiếu / 20 học viên L3 (`evidence/survey/`). Phỏng vấn P1–P3: hình thức chưa xác minh, **không tính** làm bằng chứng |

## Dùng AI vào việc gì

Nhóm dùng **Claude Code** (mỗi người một phiên) để: viết script đếm data (`evidence/count.py`), viết bản chạy thử (`codebase/`), soạn metric, chuẩn "đạt" và bộ câu thử (mã câu, lựa chọn sai lấy từ data thật), viết script chấm metric code (`eval/grade_code.py`), soạn spec và sơ đồ. Người kiểm: Đạt đọc hiểu luồng code + bước chặn, đọc output lượt 2, tự lấy dữ liệu bài Day03 và kiểm chéo nhãn Day05; Tuấn Anh kiểm trang pre-class thật và duyệt spec. Cột `pass` (`run-1`, `run-2`) do người chấm (Tuấn Anh); bản chấm thứ hai 5 câu do AI đề xuất, Hải đọc lại và đồng ý. Model trong bản chạy thử: Gemini `gemini-3.1-flash-lite`. Không dùng AI để tạo lời người được phỏng vấn hay câu trả lời khảo sát. Chi tiết: [docs/ai-usage.md](docs/ai-usage.md). Coding agent đọc [AGENTS.md](AGENTS.md).

## File mẫu — điền ở bước nào

| File | Điền ở bước guide | Mốc |
|---|---|---|
| `TEAMS.md` | 1.0 | CP1 · **đúng format**, BTC quét khi chấm |
| `canvas.md` | 1.4 | CP1, cập nhật CP2 |
| `evidence/hypothesis.md` | 1.1 | trước khi tìm bằng chứng |
| `evidence/data-mining.md` · `evidence/interviews/TEMPLATE.md` → `P1.md`… · `evidence/survey/TEMPLATE.md` | 1.2 | bắt đầu sau Zoom, xong CP3 |
| `evidence/summary.md` | 1.2 | CP3 |
| `spec.md` | §0–§2: 1.1–1.3 · §3–§5: 2.1–2.3 · §7: 2.4 · §8: 4.2 · §10: suốt | §7 chốt CP2 · §0–§7 CP3 · đủ CP4 |
| `data/DATA_CARD.md` | 2.4 | bản đầu CP2 |
| `eval/benchmark.csv` · `eval/metric_spec.yaml` | 2.4 | ≥10 câu + metric chốt CP2 · 20–30 câu CP3 |
| `codebase/` | 3.2, 3.3 | khung CP2 · AI thật CP3 |
| `eval/report.md` · `eval/README.md` | 4.1 (README mục 1–4 từ 2.4) | CP4 |
| `cost/personas.yaml` · `cost/cost-estimate.md` | 4.2 | thử 10 phiên CP3 · đủ CP4 |
| `validation/log.md` *(bonus)* | 4.3 | CP4 |
| `slides/outline.md` → `demo-slides.pdf` | 5.1 | CP4 |
| `reflection/TEMPLATE.md` → `reflection/<ten>.md` | 5.3 | 23:59 Thứ Bảy 28/11 |
| `AGENTS.md` · `docs/ai-usage.md` | khi dùng coding agent / AI | suốt |

## Bảy hạng mục bắt buộc — nằm ở file nào

| # | Hạng mục | File |
|---|---|---|
| 1 | Bằng chứng pain | `evidence/` (tổng hợp ở `evidence/summary.md`) |
| 2 | Impact có số | `spec.md` §2 |
| 3 | Thiết kế giải pháp | `spec.md` §4 |
| 4 | Bản chạy thử làm trọn lát cắt | `codebase/` · lệnh ở mục "Lệnh" |
| 5 | Định nghĩa "tốt" + bộ câu thử | `data/DATA_CARD.md` · `eval/` |
| 6 | Mô phỏng chi phí khi dùng thật | `cost/` |
| 7 | Slide + demo + video dự phòng | `demo-slides.pdf` ở thư mục gốc · video bản chạy thử (CP3, AI thật): https://youtu.be/3lQiD12fyUQ · video demo dự phòng (CP4): https://drive.google.com/file/d/1RsterjTMU1Bavff_c7p08J6R0nzPzgZy/view |
| + | *Bonus:* người dùng thử | `validation/log.md` |
