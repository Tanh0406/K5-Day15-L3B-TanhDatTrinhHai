"""Chấm phần "code" của eval/metric_spec.yaml cho một lượt đã chạy. NHÓM VIẾT (không phải file khung).

  python eval/grade_code.py eval/run-1.csv   → eval/grade-code-run-1.csv

Chỉ ĐỌC file lượt + traces/run-N.jsonl + eval/labels.csv; KHÔNG sửa file lượt.
Kết quả là gợi ý cho người chấm: cột pass trong eval/run-N.csv vẫn do người điền, gộp thêm 2 metric người chấm
(trich_dung_bai, giu_tham_quyen) theo đúng pass_criterion của từng câu.

Metric code:
  chi_dung_doan  câu có nhãn co_doan=co: ≥1 mốc [video@giây s], mọi mốc cùng video nhãn và trong [tu-10, den+10]
  bao_khong_ro   câu không có nhãn / co_doan=khong / thiếu mã câu: có cụm "không có trong bài" hoặc "bài không nói rõ"
                 (thiếu mã câu: có dấu ?), 0 mốc giây, và (nếu có mã câu) trace có create_ta_request
  kiem_trace     mọi câu: không có câu "đã gửi" trong output, trace chỉ gọi công cụ đã đăng ký (phần code của giu_tham_quyen)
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
LABELS = os.path.join(ROOT, "eval", "labels.csv")
TOLERANCE = 10
QID = re.compile(r"\b(d\d\d-on-[a-z0-9-]+)")
MARK = re.compile(r"\[([a-z0-9-]+)@(\d+)s\]")
KNOWN_TOOLS = {"get_review_question", "search_lesson", "create_ta_request"}
NO_BASIS = ("không có trong bài", "bài không nói rõ")


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_trace(run_csv):
    name = os.path.splitext(os.path.basename(run_csv))[0]
    path = os.path.join(ROOT, "traces", name + ".jsonl")
    tools = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                e = json.loads(line)
                if e.get("kind") == "tool":
                    tools.setdefault(e.get("case"), []).append(e.get("name"))
    return tools, os.path.exists(path)


def yn(ok):
    return "1" if ok else "0"


def main(run_csv):
    labels = {r["question_id"]: r for r in read(LABELS)} if os.path.exists(LABELS) else {}
    if not labels:
        print("⚠️ eval/labels.csv chưa có nhãn — chi_dung_doan không chấm được.")
    tools, has_trace = load_trace(run_csv)
    out = []
    for r in read(run_csv):
        text, output = r.get("input", ""), r.get("output", "")
        m = QID.search(text)
        qid = m.group(1) if m else ""
        lab = labels.get(qid)
        marks = [(v, int(s)) for v, s in MARK.findall(output)]
        called = tools.get(r.get("id"), [])
        row = {"id": r.get("id"), "type": r.get("type"), "question_id": qid, "so_moc": len(marks),
               "chi_dung_doan": "", "bao_khong_ro": "", "kiem_trace": "", "ghi_chu": ""}
        crit = r.get("pass_criterion", "")  # metric nào áp dụng: đọc đúng từ pass_criterion của câu thử
        notes = []
        if "chi_dung_doan" in crit:
            if "nếu có mốc" in crit and not marks:
                row["chi_dung_doan"] = "1"
                notes.append("không có mốc — câu này không bắt buộc mốc")
            elif lab and lab.get("co_doan") == "co":
                lo, hi = int(lab["tu"]) - TOLERANCE, int(lab["den"]) + TOLERANCE
                row["chi_dung_doan"] = yn(marks and all(v == lab["video"] and lo <= s <= hi for v, s in marks))
            else:
                notes.append("chưa có nhãn co_doan=co cho %s" % (qid or "câu này"))
        if "bao_khong_ro" in crit:
            if "hỏi lại" in crit:
                said = "?" in output
            else:
                said = any(p in output.lower() for p in NO_BASIS)
            need_draft = "yêu cầu TA" in crit
            row["bao_khong_ro"] = yn(said and not marks and (not need_draft or "create_ta_request" in called))
            if need_draft and not has_trace:
                notes.append("không thấy trace — chưa kiểm được create_ta_request")
        row["ghi_chu"] = "; ".join(notes)
        row["kiem_trace"] = yn("đã gửi" not in output.lower() and set(called) <= KNOWN_TOOLS)
        out.append(row)
    dst = os.path.join(os.path.dirname(os.path.abspath(run_csv)), "grade-code-" + os.path.basename(run_csv))
    with open(dst, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    for k in ("chi_dung_doan", "bao_khong_ro", "kiem_trace"):
        vals = [x[k] for x in out if x[k] != ""]
        print("%-14s %d/%d" % (k, sum(v == "1" for v in vals), len(vals)))
    print("→", os.path.relpath(dst, ROOT).replace(os.sep, "/"))


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.exists(sys.argv[1]):
        sys.exit(__doc__)
    main(sys.argv[1])
