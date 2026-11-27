"""Đếm bằng chứng pain từ data/preclass (data BTC cấp, KHÔNG nằm trong repo này).

Chạy lại được: python evidence/count.py <đường dẫn tới thư mục data/preclass của repo đề>
  vd: python evidence/count.py ../K5-L3-Day15-AI-Product-Hackathon/data/preclass
Chỉ dùng thư viện chuẩn. Chỉ in số đã tổng hợp và mã dòng ví dụ (mã đã ẩn danh), không in mã học viên.
Cách đếm (đếm gì · tập nào · lọc gì · mẫu số) ghi ở evidence/data-mining.md mục 1.
"""
import bisect
import collections
import csv
import json
import os
import sys
from datetime import datetime, timedelta

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

WINDOW = timedelta(minutes=15)   # cửa sổ "quay lại video ngay sau khi trả lời"
HARD_MIN_N = 10                  # câu "khó": có ≥10 lượt trả lời lần đầu
HARD_RATE = 0.40                 # và ≥40% lượt sai


def rows(d, name):
    with open(os.path.join(d, name), encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def pct(x, n):
    return "%d/%d (%.1f%%)" % (x, n, 100.0 * x / n) if n else "%d/0" % x


def main(d):
    t = datetime.fromisoformat
    active, video = set(), collections.defaultdict(list)
    replied, lab_open, lab_done, lab_done_keyed = [], set(), [], []
    for r in rows(d, "events.csv"):
        active.add(r["hv"])
        if r["type"] in ("video_opened", "video_seeked"):
            video[r["hv"]].append((t(r["occurred_at"]), r["lesson_id"]))
        elif r["type"] == "agent_replied":
            replied.append((r["occurred_at"][:10], json.loads(r["data"] or "{}")))
        elif r["type"] == "lab_opened":
            lab_open.add(r["hv"])
        elif r["type"] == "lab_completed":
            x = json.loads(r["data"] or "{}")
            lab_done.append(x)
            lab_done_keyed.append((r["occurred_at"], (r["hv"], x.get("lab_key")), x))
    for v in video.values():
        v.sort()

    review = [a for a in rows(d, "answers.csv") if a["nguon"] == "pre_post_post"]
    first = [a for a in review if a["lan_thu"] == "1" and a["was_correct"] in ("True", "False")]
    wrong = [a for a in first if a["was_correct"] == "False"]
    right = [a for a in first if a["was_correct"] == "True"]

    print("== Phạm vi")
    print("Học viên có hoạt động (có ≥1 dòng events.csv):", len(active))
    users = {a["hv"] for a in review}
    print("Đ1  Học viên có làm ôn tập cuối ngày / học viên có hoạt động:", pct(len(users), len(active)))

    print("\n== Sai câu ôn tập")
    print("Đ2  Lượt trả lời lần đầu bị sai / lượt trả lời lần đầu:", pct(len(wrong), len(first)))
    print("Đ3  Học viên sai ≥1 câu / học viên có làm ôn tập:", pct(len({a['hv'] for a in wrong}), len(users)))
    print("Đ4  Lượt ôn tập có co_feedback=True (thấy đáp án / lời giải ngay) / mọi lượt ôn tập:",
          pct(sum(a["co_feedback"] == "True" for a in review), len(review)))
    second = {(a["hv"], a["ref"]) for a in review if a["lan_thu"] == "2"}
    print("Đ5  Lượt sai lần đầu có lần làm thứ 2 cùng câu / lượt sai lần đầu:",
          pct(sum((a["hv"], a["ref"]) in second for a in wrong), len(wrong)))

    def back(a, same_lesson):
        at = t(a["created_at"])
        lst = video.get(a["hv"], [])
        i = bisect.bisect_right([x[0] for x in lst], at)
        for when, lesson in lst[i:]:
            if when > at + WINDOW:
                return False
            if not same_lesson or lesson == a["lesson_id"]:
                return True
        return False

    print("\n== Sau khi trả lời, có quay lại video trong 15 phút không")
    for label, same in (("video bất kỳ", False), ("video của CHÍNH bài đó", True)):
        print("Đ6  [%s] sau câu SAI: %s · sau câu ĐÚNG: %s" % (
            label, pct(sum(back(a, same) for a in wrong), len(wrong)),
            pct(sum(back(a, same) for a in right), len(right))))

    print("\n== Câu khó (≥%d lượt lần đầu, ≥%d%% sai)" % (HARD_MIN_N, HARD_RATE * 100))
    per_q = collections.defaultdict(lambda: [0, 0])
    for a in first:
        per_q[a["ref"]][1] += 1
        per_q[a["ref"]][0] += a["was_correct"] == "False"
    big = {q: v for q, v in per_q.items() if v[1] >= HARD_MIN_N}
    hard = sorted(((v[0] / v[1], q, v) for q, v in big.items() if v[0] / v[1] >= HARD_RATE), reverse=True)
    print("Đ7  Câu khó / câu có ≥%d lượt lần đầu: %s" % (HARD_MIN_N, pct(len(hard), len(big))))
    for _, q, v in hard:
        print("     %-32s sai %d/%d" % (q, v[0], v[1]))

    print("\n== Tần suất (dùng cho spec.md §2 và cost/personas.yaml)")
    span = (max(t(a["created_at"]) for a in first) - min(t(a["created_at"]) for a in first)).days + 1
    wrong_users = {a["hv"] for a in wrong}
    print("Đ10 Khoảng ngày có lượt ôn tập: %d ngày · lượt sai / học viên có sai / tháng (×30/%d): %d/%d × 30/%d = %.1f"
          % (span, span, len(wrong), len(wrong_users), span, len(wrong) / len(wrong_users) * 30 / span))
    days = collections.defaultdict(set)
    wrong_per_day = collections.Counter()
    for a in first:
        days[a["hv"]].add(a["created_at"][:10])
        if a["was_correct"] == "False":
            wrong_per_day[(a["hv"], a["created_at"][:10])] += 1
    print("Đ11 Nhóm theo số ngày có làm ôn tập (ngày theo UTC) — một 'phiên' = một ngày làm ôn tập:")
    for name, lo, hi in (("1 ngày", 1, 1), ("2–3 ngày", 2, 3), ("≥4 ngày", 4, 10 ** 6)):
        us = [u for u, v in days.items() if lo <= len(v) <= hi]
        sess = [(u, d) for u in us for d in days[u]]
        w = [wrong_per_day[s] for s in sess]
        print("     %-9s %s học viên · %.2f ngày / người trong %d ngày → %.1f phiên / người / tháng · %.2f lượt sai / phiên"
              % (name, pct(len(us), len(days)), len(sess) / len(us), span, len(sess) / len(us) * 30 / span,
                 sum(w) / len(w)))

    print("\n== Bối cảnh: trợ giảng hiện tại (giả thuyết 1)")
    mc = [x for _, x in replied if "missing_context" in x]
    print("Đ8  agent_replied có missing_context=True / agent_replied có khoá này:",
          pct(sum(x["missing_context"] is True for x in mc), len(mc)))
    since = [x for day, x in replied if day >= "2026-11-13" and "moc_trich_dan" in x]
    print("Đ9  agent_replied từ 13/11 có ≥1 mốc trích dẫn / agent_replied từ 13/11 có khoá moc_trich_dan:",
          pct(sum(bool(x["moc_trich_dan"]) for x in since), len(since)))
    print("Đ9b agent_replied từ 13/11 KHÔNG có mốc trích dẫn nào (vế 'không có mốc' của giả thuyết 1):",
          pct(sum(not x["moc_trich_dan"] for x in since), len(since)))

    print("\n== Bối cảnh: mini lab (hướng C ở spec §2)")
    skipped = [x for x in lab_done if x.get("skipped") is True]
    print("Đ12 dòng lab_completed có skipped=true / mọi dòng lab_completed:", pct(len(skipped), len(lab_done)))
    print("     trong đó bỏ qua khi chưa làm bước nào (steps_done=0) / dòng bỏ qua:",
          pct(sum(x.get("steps_done") == 0 for x in skipped), len(skipped)))
    pairs = {}   # (học viên, lab) → dòng lab_completed cuối cùng (một người có thể làm lại cùng lab)
    for at, k, x in sorted(lab_done_keyed):
        pairs[k] = x
    print("     tính theo cặp (học viên, lab), giữ lượt cuối: skipped=true", pct(
        sum(x.get("skipped") is True for x in pairs.values()), len(pairs)))
    print("     học viên có mở ≥1 mini lab (lab_opened):", len(lab_open))

    print("\n== 5 ví dụ: lượt sai lần đầu ở câu khó, không quay lại video của bài trong 15 phút (mã dòng answers.csv)")
    hard_q = {q for _, q, _ in hard}
    ex = [a for a in sorted(wrong, key=lambda a: a["created_at"]) if a["ref"] in hard_q and not back(a, True)]
    for a in ex[:5]:
        print("     %s · câu %s · lần 1 sai · co_feedback=%s · %s UTC" % (a["id"], a["ref"], a["co_feedback"], a["created_at"][:16]))


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
