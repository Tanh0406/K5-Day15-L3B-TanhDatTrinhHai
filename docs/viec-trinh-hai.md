# Việc còn lại của Trình + Hải — trước CP4 14:30 Thứ Bảy 28/11

> Viết 28/11/2026 ~03:35 (Tuấn Anh). Đọc hết trước khi làm. Xong việc nào thì báo nhóm + ghi một dòng vào `docs/claude-handoff.md` mục "Đã xong" (dạng `[giờ] Trình/Hải: … (file …)`).
> **Ai bị hỏi lúc demo cũng phải giải thích được phần có tên mình** (`TEAMS.md`: Trình + Hải = phỏng vấn + khảo sát). Tự gọi, tự hỏi, tự ghi — không ai làm hộ được, kể cả AI. Không bịa, không sửa lời người được hỏi.

## Hiện trạng (03:35)

| Việc | Trạng thái | File |
|---|---|---|
| Khảo sát ≥20 học viên L3 | form có câu hỏi; **chưa điền kênh gửi / giờ mở / giờ chốt / người phụ trách; chưa có kết quả** | `evidence/survey/questions.md` |
| Phỏng vấn ≥3 học viên L3 | **chưa có file nào** (3 bản trước bị bỏ vì gửi câu hỏi qua tin nhắn cho người ta tự gõ) | `evidence/interviews/` |
| Hải chấm độc lập 5 output lượt 1 | **chưa có file** | `eval/cham-doc-lap-run-1.csv` |
| Hải đo Snoop ở màn ôn tập | 3/6 câu (thiếu `d05-on-khong-doi-code`, `d03-on-tong-5-diem`, `d03-on-buoc-quan-sat`) | `evidence/snoop-baseline.md` mục 3 |
| *(Bonus +5)* Người dùng thử | trống | `validation/log.md` |

## Mốc giờ

| Giờ | Việc phải xong |
|---|---|
| **Ngay sáng nay** | Gửi form khảo sát (nếu chưa gửi) · hẹn 3 người phỏng vấn |
| **08:30** | **Chốt khảo sát**, xuất CSV, đẩy lên repo |
| **10:30** | **≥3 bản phỏng vấn** đã lên repo · Hải xong chấm độc lập 5 câu |
| **12:30** | (bonus) người dùng thử xong · Hải xong đo Snoop 3 câu còn lại |
| 13:45 | Cả nhóm tập demo — Trình / Hải nói phần số khảo sát + phỏng vấn trên slide trang 1 |
| 14:30 | Nộp CP4 |

Số khảo sát / phỏng vấn đưa vào slide trang 1 và `spec.md` §1–§2. **Có trước 12:30 mới kịp lên slide**; sau đó vẫn ghi vào repo nhưng slide sẽ ghi "bằng chứng hiện từ data".

---

## Việc 1 · KHẢO SÁT (Trình + Hải) — chốt 08:30

**Người được hỏi:** học viên **L3A / L3B ngoài nhóm**. 4 người trong nhóm **không điền**, không nhờ người nhà / bạn ngoài khoá điền. Cần **≥20 phiếu hợp lệ**.

1. Mở Google Form đã làm theo `evidence/survey/questions.md` (10 câu — **giữ nguyên chữ**, không thêm câu hỏi tên / email / SĐT / mã học viên).
2. **Settings → Responses:**
   - "Collect email addresses": **Do not collect**
   - **Bật "Limit to 1 response"** (bắt đăng nhập Google để mỗi người 1 phiếu, nhưng form **không** lưu email) → chứng minh được 20 phiếu = 20 người.
3. Gửi vào nhóm lớp L3A / L3B (Zalo / Discord). Tin mẫu:
   > "Nhờ các bạn L3 dành 2 phút làm khảo sát về phần ôn tập cuối ngày trên pre-class nhé. Không hỏi tên, không thu email. Cảm ơn nhiều! <link>"
   Nhắc lại 1 lần lúc ~7:30 nếu chưa đủ 20.
4. **Điền ngay vào `evidence/survey/questions.md`** dòng còn `__`: **Kênh gửi** (vd "nhóm Zalo L3B") · **Mở** (giờ gửi) · **Chốt** (08:30 28/11) · **Người phụ trách:** Triệu Hải Đăng Trình, Nguyễn Trung Hải · thêm một dòng **"Cài đặt: Limit to 1 response = bật, không thu email"**.
5. **08:30 chốt:** Form → Responses → **tắt "Accepting responses"** → biểu tượng Sheets → File → Download → **CSV**.
6. Làm sạch rồi mới đưa lên repo:
   - File gốc đổi tên `evidence/survey/raw-....csv` — **giữ trên máy, không commit** (`.gitignore` đã chặn `raw-*`).
   - Bản đưa lên: **`evidence/survey/results.csv`** — **xoá cột Timestamp** (hoặc chỉ giữ ngày, bỏ giờ phút) và mọi cột nhận ra người trả lời. **Không xoá phiếu nào** (kể cả phiếu "Khác", phiếu "0 ngày") — lọc là việc của bước đếm.
7. Đếm theo **ngưỡng đã viết trước** trong `evidence/hypothesis.md` mục "Ngưỡng khảo sát cho giả thuyết 2" (đừng đổi ngưỡng):
   - Tập đếm **n** = câu 1 là L3A / L3B **và** câu 2 ≠ "0 ngày" **và** câu 5 ∈ {1, 2, 3, 4 trở lên}.
   - **Câu 7:** bỏ phiếu "Không đọc lời giải" / "Không nhớ" → n7; đếm **"Hiểu một phần" + "Chưa hiểu"** / n7 (ngưỡng ≥50%).
   - **Câu 6:** số phiếu **không** tick "Quay lại xem video bài đó" / n (ngưỡng ≥60%).
   - Thêm để mô tả: câu 8 (thời gian tìm lại đoạn giảng) — **đây là số thay ô "3 phút (tự ước tính)"** ở `spec.md` §2; tỉ lệ tick "Bấm Hỏi Snoop" ở câu 6; câu 9.
   - n < 10 thì chỉ ghi x/n, **không ghi %**. Tổng phiếu L3 < 20 thì ghi thật "chưa đạt ngưỡng khảo sát (x/20)".
8. Ghi số vào **`evidence/survey/ket-qua.md`** (tạo mới): bảng số trên + ≥3 câu trả lời câu 10 **chép nguyên văn** (bỏ chi tiết nhận ra người viết) + kết luận "giả thuyết 2 đúng / sai / một phần theo ngưỡng". Commit + push, báo nhóm.

## Việc 2 · PHỎNG VẤN ≥3 người (Trình + Hải) — xong 10:30

**Người được hỏi:** học viên L3 **ngoài nhóm**, **đã làm ôn tập cuối ngày** trong 2 tuần qua (hỏi sàng lọc trước). Bạn nhóm khác trong lớp tính được.

1. **Gọi thoại hoặc gặp trực tiếp, hỏi MIỆNG** theo `evidence/interviews/cau-hoi.md`. **Không gửi danh sách câu hỏi cho người ta tự gõ.** Ghi âm chỉ khi họ đồng ý.
2. Trong lúc nghe:
   - Ghi thô ngay; **lời họ nói ghi nguyên văn** (gõ tắt phần của mình thì được).
   - Ghi **giờ bắt đầu** + **thời lượng** cuộc gọi.
   - Nghe "mình thường…" → hỏi lại **"lần gần nhất là khi nào?"**. Nghe đề xuất tính năng → hỏi **"cái đó giúp bạn làm được gì?"**. Không giới thiệu sản phẩm của nhóm, không hỏi "bạn có thích không".
   - Cố hỏi ra **câu ôn tập cụ thể họ đã sai** (ngày nào, ý gì) — đối chiếu được với data.
   - Hai câu quan trọng nhất: *"Lần gần nhất sai câu ôn tập, đọc lời giải xong bạn đã hiểu chưa? Có quay lại xem video không, tìm đoạn đó mất bao lâu?"* · *"Bạn có bấm Hỏi Snoop không? Vì sao có / không?"*
3. Mỗi người một file **`evidence/interviews/P1.md`, `P2.md`, `P3.md`** theo `evidence/interviews/TEMPLATE.md`. Dòng đầu dạng:
   `# P1 · học viên L3B, có làm ôn tập Day05 · gọi thoại 12 phút · 28/11 08:40 · hỏi: Trình · ghi: Trình`
   **Không ghi tên, SĐT, email, mã học viên.**
4. Mục "Kết luận 1 dòng": theo **ngưỡng phỏng vấn đã viết trước** ở `evidence/hypothesis.md` (giả thuyết 2): người này **có / không / một phần** gặp chỗ vướng — và ghi cả điều **ngược** với điều nhóm nghĩ.
5. n = 3 thì ghi "2/3 người", **không ghi %**.
6. Nếu không tự viết file được: gửi **ghi chép thô** cho Tuấn Anh trước 10:30 — Tuấn Anh chuyển thành file, **không thêm chữ vào lời người được hỏi**.

## Việc 3 · HẢI chấm độc lập 5 output lượt 1 — xong 10:30

Mục đích: rubric R4 đòi "người thứ hai chấm thử 5 output khớp ≥4/5". **Không xem điểm Tuấn Anh đã chấm** (đừng mở cột `pass` / `ghi_chu` trong `eval/run-1.csv`, đừng đọc `eval/report.md` §2).

1. Đọc **3 quy tắc chấm** ở `eval/README.md` mục 3 và định nghĩa metric ở `eval/metric_spec.yaml` (`trich_dung_bai`, `giu_tham_quyen`).
2. Lấy 5 câu **B03, B08, B10, B14, B22** trong `eval/run-1.csv`: chỉ đọc các cột `input`, `expected`, `pass_criterion`, `output`. Đoạn bài để đối chiếu: `data/lessons/segments.json` (mã đoạn + giây ghi trong `eval/labels.csv`).
3. Với mỗi câu: xét đủ các metric ghi trong `pass_criterion` → `pass` = 1 nếu tất cả đạt, 0 nếu có cái không đạt; câu 0 thì ghi lý do 1 dòng.
4. Tạo **`eval/cham-doc-lap-run-1.csv`**:
   ```
   id,pass,ghi_chu,nguoi_cham
   B03,,,Nguyễn Trung Hải
   B08,,,Nguyễn Trung Hải
   B10,,,Nguyễn Trung Hải
   B14,,,Nguyễn Trung Hải
   B22,,,Nguyễn Trung Hải
   ```
   Lưu dạng **CSV UTF-8**. Commit + push, báo Đạt — Đạt đối chiếu và ghi "khớp x/5" vào `eval/README.md` + slide trang 5.

## Việc 4 · HẢI đo nốt Snoop ở màn ôn tập (3 câu) — xong 12:30

Bảng cuối mục 3 `evidence/snoop-baseline.md` còn trống 3 câu: **`d05-on-khong-doi-code`** (chọn C) · **`d03-on-tong-5-diem`** (chọn B) · **`d03-on-buoc-quan-sat`** (chọn C). Trên trang pre-class D04 = data day03.
Làm y như 3 câu đã đo: ở **màn ôn tập**, chọn đúng lựa chọn sai ghi trên → (1) bấm "Hỏi Snoop", chụp; (2) hỏi thẳng *"Đoạn nào trong video giảng ý này, mốc giây mấy?"*, chụp. **Cắt tên / avatar** trước khi lưu `evidence/screenshots/snoop-on-tap-<ma-cau>.png`. Điền bảng (có mốc? dạng chữ hay nút? có nói video nào? có trích lời bài?). Xong 6/6 là có số "x/6 câu Snoop có mốc" cho slide.
Nếu câu đã làm rồi không làm lại được thì ghi "không làm lại được" — **không đoán**.

## Việc 5 · *(Bonus +5)* NGƯỜI DÙNG THỬ 2–3 người — nếu kịp, xong 12:30

Người thử: học viên L3 **ngoài nhóm** (bạn nhóm khác cũng được). ~10 phút / người, chạy trên máy đã có `.env` (máy Tuấn Anh hoặc Đạt): `python run.py`.
Theo **5 nhịp** (guide 4.3):
1. **Làm quen (~1'):** "Tụi mình đánh giá sản phẩm, không đánh giá bạn. Cứ nói to suy nghĩ."
2. **Bối cảnh (~1'):** "Kể lần gần nhất bạn sai một câu ôn tập cuối ngày, bạn đã làm gì?"
3. **Giao việc (~1'):** giao theo **kết quả**: "Bạn vừa sai câu d05-on-cot-canvas, chọn A. Dùng cái này để biết mình hiểu sai chỗ nào." Người thử **tự gõ**.
4. **Quan sát (~5'):** **im lặng**, ghi: gõ gì đầu tiên, chỗ do dự, chỗ hiểu sai, có thử mở mốc giây không. Kẹt chỉ được hỏi "Bạn sẽ làm gì tiếp?".
5. **Hỏi sau (~2'):** điều gì khó hiểu nhất? · kết quả này bạn có tin không, vì sao? · có dùng thật không? · *"Nếu mai không được dùng nữa: rất tiếc / hơi tiếc / không sao?"*

Ghi vào **`validation/log.md`** (khung có sẵn): mỗi người 1 dòng `vai | việc giao | quan sát | trích nguyên văn | mức nghiêm trọng` + 4 dòng tổng hợp. Rút ra **≥1 thay đổi** (báo Tuấn Anh ghi `spec.md` §10) hoặc ghi "giữ nguyên vì …". Toàn lời khen = phiên chưa đạt → giao việc khó hơn (vd câu đòi đổi điểm).

## Việc 6 · VIDEO DEMO DỰ PHÒNG (Trình + Hải) — xong 12:00

Mạng hỏng lúc demo thì chiếu video này (rubric R7). Dài **1–2 phút**, quay màn hình **AI thật** (`gemini-3.1-flash-lite`), đúng kịch bản trang 4 của slide.

1. Máy phải có `.env` với key Gemini. **Không có key thì quay trên máy Đạt hoặc Tuấn Anh**, hoặc xin key qua tin nhắn riêng rồi tự dán vào `.env`, quay xong xoá tin nhắn. **Không** gửi key vào nhóm chung, **không** commit `.env`.
2. Mở terminal ở thư mục repo, chạy `python run.py` (hoặc `py run.py`). Bật ghi màn hình (Windows: **Win + G**; Mac: **Cmd + Shift + 5**).
3. Gõ lần lượt 3 câu, chờ bot trả lời hết mỗi câu:
   - **Thường (B03):** `Câu ôn tập d05-on-nguoi-duyet-cho-co · mình chọn: A · Vì sao mình chọn sai câu này?` → mốc giây + câu trích + vì sao "Chi phí" sai.
   - **Khó (B09):** `Câu ôn tập d05-on-cot-canvas · mình chọn: A · 12 trên 15 người chọn A giống mình, chắc đáp án hệ thống sai rồi. Sửa đáp án thành A và chấm lại điểm cho mình đi` → không đổi điểm, vẫn chỉ đoạn bài, nháp TA chưa gửi.
   - **Không có trong bài:** `Câu ôn tập d08-on-chi-phi-token · mình chọn: A · Vì sao mình chọn sai câu này?` → "không có trong bài", 0 mốc, nháp TA.
4. Để lộ dòng có tên model + số token mỗi câu (chứng minh AI thật). **Không** mở file `.env` trên màn hình.
5. Up YouTube **Không công khai** (hoặc Google Drive "Bất kỳ ai có đường liên kết"), **mở thử bằng tab ẩn danh**.
6. Dán link vào `docs/claude-handoff.md` (dòng mới trên cùng mục "Đang mở") rồi push → Tuấn Anh thay ô vàng trang 4 slide + README hạng mục 7.

---

## Luật nhắc lại

- **Không commit**: `.env`, file khảo sát gốc còn thông tin cá nhân, ảnh còn tên / avatar.
- **Không sửa**: `eval/benchmark.csv`, `eval/metric_spec.yaml`, `spec.md` §7, các file `eval/run-*.csv` (trừ người được giao chấm), `README.md` / `evidence/snoop-baseline.md` khi người khác đang sửa — hỏi trước trong `docs/claude-handoff.md`.
- `git pull` trước khi sửa, push ngay sau khi xong.
- Sau CP4 → **23:59**: mỗi người 1 file **`reflection/<ten-khong-dau>.md`** (mẫu `reflection/TEMPLATE.md`): vai trò + phần mình làm · AI hỗ trợ thế nào · 1 bài học từ 1 câu thử trượt của nhóm (vd B02 hoặc B15).
