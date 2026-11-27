"""Kiểm dữ liệu bài + nhãn TRƯỚC khi chạy lượt eval. NHÓM VIẾT (không phải file khung).

  python eval/check_data.py

Kiểm data/lessons/questions.json, data/lessons/segments.json, eval/labels.csv và độ phủ của eval/benchmark.csv.
Chỉ đọc, không sửa file. Còn dòng "(giả)" hoặc lỗi → in "CHƯA SẴN SÀNG CHẠY LƯỢT 1".
"""
import csv
import json
import os
import re
import sys

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QID = re.compile(r"\b(d\d\d-on-[a-z0-9-]+)")
VIDEO = re.compile(r"^d\d\d-[a-z0-9-]+$")
DATA_DAYS = {"d03", "d05"}  # ngày học có dựng dữ liệu bài (data/DATA_CARD.md); câu ngày khác cố ý không có


def load_json(name):
    with open(os.path.join(ROOT, "data", "lessons", name), encoding="utf-8") as f:
        return json.load(f)


def is_fake(obj):
    return "(giả)" in json.dumps(obj, ensure_ascii=False) or "GIẢ" in str(obj.get("_ghi_chu", ""))


def main():
    err, warn = [], []
    questions, segments = load_json("questions.json"), load_json("segments.json")
    qids = {}
    for q in questions:
        i = q.get("id", "?")
        if i in qids:
            err.append("questions: id trùng %s" % i)
        qids[i] = q
        opts = q.get("lua_chon") or {}
        if len(opts) < 2:
            err.append("questions %s: cần ≥2 lựa chọn" % i)
        if q.get("dap_an") not in opts:
            err.append("questions %s: dap_an %r không có trong lua_chon" % (i, q.get("dap_an")))
        if not (q.get("de") or "").strip():
            err.append("questions %s: thiếu đề" % i)
        if i[:3] not in DATA_DAYS:
            warn.append("questions %s: ngày %s không nằm trong ngày có dữ liệu bài %s" % (i, i[:3], sorted(DATA_DAYS)))
    codes, videos = set(), {}
    for s in segments:
        c = s.get("code", "?")
        if c in codes:
            err.append("segments: code trùng %s" % c)
        codes.add(c)
        v = s.get("video", "")
        if not VIDEO.match(v):
            err.append("segments %s: mã video %r sai dạng (vd d05-r1-v03)" % (c, v))
        try:
            tu, den = int(s.get("tu")), int(s.get("den"))
            if not 0 <= tu < den:
                err.append("segments %s: cần 0 ≤ tu < den (đang %s, %s)" % (c, tu, den))
            videos.setdefault(v, []).append((tu, den))
        except (TypeError, ValueError):
            err.append("segments %s: tu / den phải là số giây" % c)
        if len((s.get("text") or "").split()) < 8:
            warn.append("segments %s: đoạn trích quá ngắn (<8 từ) — câu trích ≥4 từ sẽ khó khớp" % c)
    fake_q = [q.get("id") for q in questions if is_fake(q)]
    fake_s = [s.get("code") for s in segments if is_fake(s)]

    labels = {}
    path = os.path.join(ROOT, "eval", "labels.csv")
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            i = r.get("question_id", "")
            labels[i] = r
            if i not in qids:
                err.append("labels %s: không có trong questions.json" % i)
            if r.get("co_doan") not in ("co", "khong"):
                err.append("labels %s: co_doan phải là co / khong" % i)
            if r.get("co_doan") == "co":
                v = r.get("video", "")
                try:
                    tu, den = int(r["tu"]), int(r["den"])
                except (TypeError, ValueError, KeyError):
                    err.append("labels %s: tu / den phải là số giây" % i)
                    continue
                if v not in videos:
                    err.append("labels %s: video %s không có đoạn nào trong segments.json → công cụ không bao giờ tra ra" % (i, v))
                elif not any(a <= den and tu <= b for a, b in videos[v]):
                    err.append("labels %s: khoảng [%s, %s] không chồng lên đoạn nào của %s" % (i, tu, den, v))
            if not (r.get("nguoi_gan") or "").strip() or not (r.get("nguoi_kiem") or "").strip():
                warn.append("labels %s: thiếu người gán / người kiểm" % i)

    bench_q = set()
    with open(os.path.join(ROOT, "eval", "benchmark.csv"), encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            m = QID.search(r.get("input", ""))
            if m:
                bench_q.add(m.group(1))
    for i in sorted(bench_q):
        in_days = i[:3] in DATA_DAYS
        if in_days and i not in qids:
            err.append("benchmark dùng %s nhưng questions.json chưa có" % i)
        if in_days and i not in labels:
            err.append("benchmark dùng %s nhưng eval/labels.csv chưa có nhãn" % i)
        if not in_days and i in qids:
            err.append("%s (ngày ngoài dữ liệu) lại có trong questions.json — câu thử nhánh 'không có trong bài' sẽ sai" % i)

    print("questions: %d câu (%d còn giả) · segments: %d đoạn (%d còn giả) · labels: %d nhãn · benchmark dùng %d mã câu"
          % (len(questions), len(fake_q), len(segments), len(fake_s), len(labels), len(bench_q)))
    if fake_q:
        err.append("còn câu giả: %s" % ", ".join(fake_q))
    if fake_s:
        err.append("còn đoạn giả: %s" % ", ".join(fake_s))
    for w in warn:
        print("  ⚠️ " + w)
    for e in err:
        print("  ❌ " + e)
    print("CHƯA SẴN SÀNG CHẠY LƯỢT 1" if err else "Sẵn sàng chạy lượt 1.")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
