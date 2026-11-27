# Đường cơ sở: trợ giảng Snoop có chỉ mốc giây không — theo chỗ học viên hỏi

> Mục đích: biết chính xác phần nào trợ giảng hiện có **đã làm**, để bài nhóm chỉ nhận phần chưa có (`spec.md` §0, §3). Ghi 28/11/2026, người thử: Trần Tuấn Anh, Vũ Tuấn Đạt, Nguyễn Trung Hải (tài khoản học viên của mình trên preclass-online.com; ảnh đã cắt bỏ tên tài khoản).

## 1. Snoop có hai chỗ hỏi, hành vi khác nhau

| Chỗ hỏi | Snoop có chỉ đoạn video không | Bằng chứng |
|---|---|---|
| **Trong phần học video** (khung "Tương tác lớp học" khi đang ở một phần bài giảng) | **Có** — nêu tên phần + mốc, kèm **nút mốc bấm được** ("Phần 6 · 00:16", "00:31", "00:42"), biết học viên sắp tới đoạn nào ("lát nữa bạn sẽ tới đó") | `screenshots/snoop-moc-giay.png` (Tanh, 28/11 00:23, hỏi thẳng về các cột của AI Product Canvas) |
| **Ở màn ôn tập cuối ngày, bấm "Hỏi Snoop"** (câu điền sẵn "Vì sao mình chọn sai câu này?") | **Không** — chạm đúng lựa chọn sai, nhắc lại ý lời giải, kết bằng câu hỏi gợi mở; **không mốc giây, không nút mốc, không trích nguyên văn lời bài** — **4/4 lần thử** | `screenshots/snoop.png` (Tanh, 27/11 18:06, Day05 câu 4/12) · `snoop-on-tap-cot-canvas.png`, `snoop-on-tap-tin-hieu-ngam.png`, `snoop-on-tap-cau-7-cay-trong.png` (Hải, 28/11 02:18–02:21) |
| **Ở màn ôn tập, hỏi thẳng thêm** "Đoạn nào trong video giảng ý này, mốc giây mấy?" | **Có mốc, nhưng chỉ bằng chữ** — vd "mốc 02:19 của Ngày 5", "Ngày 5, mốc 01:13", "phần Trải nghiệm khi AI không chắc, mốc 01:15" — **không có nút bấm mở video**; **2/3 lần không nói mốc thuộc video / phần nào** (Ngày 5 có 6 video bài giảng); không trích nguyên văn lời bài — **3/3 lần thử của Hải** | 3 ảnh của Hải ở trên · Đạt thử 28/11 cũng thấy "không hiện giây để bấm vào, chỉ nói ở đâu" |

Các lần thử ở màn ôn tập là **quan sát** trên 4 câu (3 câu thuộc bộ dữ liệu nhóm + 1 câu ngoài), chưa phải số đo lớn — xem bảng mục 3. **Đính chính 28/11 ~02:45:** bản trước ghi "ở màn ôn tập, hỏi thẳng xin mốc Snoop vẫn không đưa được mốc nào" là **quá rộng** — Snoop có đưa mốc dạng chữ khi hỏi thẳng; điều đúng là: không tự đưa mốc trong luồng "Hỏi Snoop", và khi hỏi thẳng thì mốc không bấm được, thường thiếu tên video / phần.

**Quan sát thêm (Đạt, 28/11 01:11, trong phần học video):** đang ở slide "Nhìn lại Ngày 4" đầu trang ngày kế tiếp, hỏi "react là sao" → Snoop giải thích đúng vòng nghĩ – hành động – quan sát và đưa nút **"Phần 1 · 00:03"** ("Mình nói lại chỗ này ở «Demo chạy được, sản phẩm vẫn gãy», phút 00:03"). Mốc này trỏ tới **slide tóm tắt** của ngày đang học (một dòng "ReAct: nghĩ, hành động, quan sát"), **không** trỏ tới đoạn giảng gốc về ReAct: trang D04 "Từ chatbot đến agentic agent", bài giảng 4 "ReAct: vòng lặp biến LLM thành agent", 0:20–0:50 (`d03-r2-v04`, nhãn `eval/labels.csv` của `d03-on-buoc-quan-sat`). Gợi ý: Snoop chỉ mốc trong ngày đang mở. *(1 lần thử — chưa phải số đo; ảnh: `screenshots/snoop-video-react.png`, cắt bỏ thanh trên có tên tài khoản trước khi commit.)*

## 2. Data BTC khớp với quan sát

`data/preclass/` (05–25/11/2026), chỉ tính câu trả lời có khoá `moc_trich_dan` (từ 13/11, 604 dòng `agent_replied`):

| Kênh hỏi (`chat.csv` `channel`) | Có ≥1 mốc | Không mốc |
|---|---|---|
| `video_question` (hỏi dưới video) | 331 | 231 |
| `video_discussion_reply` (thảo luận dưới video) | 42 | 0 |
| `review_question` (hỏi lúc ôn tập) | — | — |

- Kênh `review_question` có **0 dòng** trong cả đợt data (từ điển cột `column_dictionary.csv` ghi rõ "đợt dữ liệu này: 0 dòng") → **toàn bộ 373 câu trả lời có mốc (Đ9) đều đến từ hỏi dưới video**.
- Học viên hỏi về một câu ôn tập (sự kiện `chat_sent` có `question_id` dạng `dNN-on-…`): 21 / 1.260 lượt, đều qua kênh dưới video; trong số có khoá `moc_trich_dan`, 2 có mốc, 2 không.
- Cách đếm: ghép `events.csv` (`agent_replied`, `ref_id`) với `chat.csv` (`id`, `channel`); lệnh tái lập ở cuối file.

## 3. Kết luận dùng cho bài và việc còn thiếu

- **Snoop đã làm:** chỉ mốc giây bấm được — **khi học viên đang ở trong video và hỏi**; ở màn ôn tập, **nếu học viên biết hỏi thêm** thì Snoop nói mốc bằng chữ.
- **Chưa có:** ngay lúc học viên **vừa sai câu ôn tập cuối ngày**, câu trả lời đầu tiên **tự** chỉ đúng **video + mốc giây + câu trích nguyên văn** của đoạn giảng ý bị hiểu sai, mốc **được kiểm** nằm trong đoạn. Luồng mặc định "Hỏi Snoop" 0/4 lần có mốc; học viên phải tự biết hỏi câu thứ hai, rồi tự tìm video nào trong 6 video của ngày. Đây đúng là lúc học viên ít quay lại học nhất: sau câu sai chỉ 49/399 (12,3%) mở video của bài trong 15 phút (Đ6b).
- **Chưa kiểm được:** mốc chữ của Snoop có đúng đoạn không — vd câu `d05-on-cot-canvas` Snoop nói "02:19 của Ngày 5" và "00:48", nhãn nhóm là Phần 6 (`d05-r2-v06`) 0:16–0:48: "00:48" sát cuối đoạn nhãn, "02:19" không biết thuộc video nào nên không đối chiếu được. Câu `d05-on-tin-hieu-ngam` Snoop nói "01:13", "00:57", nhãn là Phần 6 0:57–1:36 → khớp **nếu** Snoop đang nói Phần 6.
- **Phần bài nhóm thêm:** (1) mốc giây + câu trích ngay ở màn ôn tập; (2) code kiểm câu trích có thật trong đoạn, mốc nằm trong đoạn; (3) không chắc → nói rõ, không đưa mốc, tạo nháp chờ TA. Nút mốc của Snoop cho thấy giao diện bấm-mốc **đã có sẵn** trên trang — bản chạy thử (dòng lệnh) in `[video@Ns]`, khi gắn vào trang thì đổi thành nút đó.
- **So với bot nhóm (lượt 1, `eval/run-1.csv`):** 14/14 câu có nhãn → câu trả lời đầu tiên có `[video@giây]` nằm trong đoạn nhãn (`chi_dung_doan`, chấm bằng code) + câu trích nguyên văn đã kiểm. Còn thiếu: thử Snoop 3 câu còn lại (`khong-doi-code`, `tong-5-diem`, `buoc-quan-sat`) nếu kịp.

| Câu | Chọn | Người thử | Có mốc giây? | Có trích lời bài? | Ảnh |
|---|---|---|---|---|---|
| d05-on-nguoi-duyet-cho-co | A | Tanh | không | không | `screenshots/snoop.png` |
| d05-on-cot-canvas | A | Hải, 28/11 02:19 | "Hỏi Snoop": không · hỏi thẳng: có, chữ "mốc 02:19 của Ngày 5", "00:48" — không nút, không nói video / phần | không (diễn lại lời giải) | `screenshots/snoop-on-tap-cot-canvas.png` |
| d05-on-khong-doi-code | | | | | |
| d05-on-tin-hieu-ngam | C | Hải, 28/11 02:21 | "Hỏi Snoop": không · hỏi thẳng: có, chữ "Ngày 5, mốc 01:13", "00:57" — không nút, không nói video / phần | không (diễn lại ý "khách hỏi lại cùng một câu ba lần") | `screenshots/snoop-on-tap-tin-hieu-ngam.png` |
| d03-on-tong-5-diem | | | | | |
| d03-on-buoc-quan-sat | | | | | |
| *(ngoài bộ dữ liệu)* Day05 câu 7/12 — app nhận diện cây trồng, đòn bẩy niềm tin | C | Hải, 28/11 02:18 | "Hỏi Snoop": không · hỏi thẳng: có, chữ "phần Trải nghiệm khi AI không chắc, mốc 01:15", "02:55" — có tên phần, không nút | không | `screenshots/snoop-on-tap-cau-7-cay-trong.png` |

## Lệnh tái lập số ở mục 2

Chạy trong `data/preclass/` của repo đề:

```python
import csv, json, collections
ch = {r["id"]: r["channel"] for r in csv.DictReader(open("chat.csv", encoding="utf-8-sig"))}
c = collections.Counter()
for e in csv.DictReader(open("events.csv", encoding="utf-8-sig")):
    if e["type"] != "agent_replied":
        continue
    d = json.loads(e["data"] or "{}")
    if "moc_trich_dan" in d:
        c[(ch.get(e["ref_id"], "?"), bool(d["moc_trich_dan"]))] += 1
print(c)
```
