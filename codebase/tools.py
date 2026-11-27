"""Công cụ của bài toán — khớp bảng công cụ ở spec.md §4.

Dữ liệu đọc từ data/lessons/ (mô tả ở data/DATA_CARD.md, Dataset 2):
    questions.json  câu ôn tập cuối ngày: đề, lựa chọn, đáp án, lời giải đang hiện trên pre-class
    segments.json   đoạn trích lời giảng có mã video + khoảng giây
Nhãn đáp án để chấm (eval/labels.csv) KHÔNG được công cụ nào đọc.

Không công cụ nào gửi tin hay sửa dữ liệu thật: yêu cầu cho TA chỉ là bản nháp chờ người duyệt.
"""
import json
import os
import re
import unicodedata

from tracing import tool, TOOLS  # noqa: F401

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LESSONS = os.path.join(ROOT, "data", "lessons")
MAX_SEGMENTS = 3  # số đoạn tối đa đưa cho model — đủ để chọn, ít để không loãng

DRAFTS = []  # bản nháp yêu cầu TA trong phiên chạy (không gửi đi đâu)


def _load(name):
    path = os.path.join(LESSONS, name)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize(text):
    """Chữ thường, bỏ dấu tiếng Việt, bỏ dấu câu — dùng để so khớp từ khoá và câu trích."""
    text = unicodedata.normalize("NFD", (text or "").lower()).replace("đ", "d")
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def day_of(question_id):
    """'d05-on-cot-canvas' → 'd05'."""
    m = re.match(r"(d\d\d)-", question_id or "")
    return m.group(1) if m else ""


@tool
def get_review_question(question_id: str) -> dict:
    """get_review_question · Input: mã câu ôn tập (vd d05-on-cot-canvas).
    Output: {"id", "de", "lua_chon": {"A": …}, "dap_an", "loi_giai"} hoặc {} nếu dữ liệu không có câu này.
    Tác động ra ngoài: không (chỉ đọc data/lessons/questions.json)."""
    for q in _load("questions.json"):
        if q.get("id") == question_id:
            return {k: q.get(k) for k in ("id", "de", "lua_chon", "dap_an", "loi_giai")}
    return {}


@tool
def search_lesson(query: str, day: str) -> list:
    """search_lesson · Input: câu tra (đề + lựa chọn), mã ngày (vd d05).
    Output: tối đa 3 đoạn {"code", "video", "tu", "den", "text"} cùng ngày học, xếp theo số từ khoá trùng; [] nếu không có.
    Tác động ra ngoài: không (chỉ đọc data/lessons/segments.json)."""
    words = {w for w in normalize(query).split() if len(w) > 2}
    scored = []
    for s in _load("segments.json"):
        if not s.get("video", "").startswith(day):
            continue
        overlap = len(words & set(normalize(s.get("text", "")).split()))
        if overlap:
            scored.append((overlap, s))
    scored.sort(key=lambda x: -x[0])
    return [{k: s.get(k) for k in ("code", "video", "tu", "den", "text")} for _, s in scored[:MAX_SEGMENTS]]


@tool
def create_ta_request(question_id: str, reason: str) -> dict:
    """create_ta_request · Input: mã câu ôn tập, lý do cần TA kiểm.
    Output: bản nháp {"trang_thai": "nhap_cho_duyet", "question_id", "reason"}.
    Tác động ra ngoài: KHÔNG gửi — chỉ tạo bản nháp chờ người duyệt (chỗ người duyệt ở spec.md §4)."""
    draft = {"trang_thai": "nhap_cho_duyet", "question_id": question_id or "", "reason": reason}
    DRAFTS.append(draft)
    return draft
