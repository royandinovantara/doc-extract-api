import re

NUM = re.compile(r"\d[\d.,]*\d|\d")
DATE = re.compile(r"\b(\d{1,2})[/\-.](\d{1,2})[/\-.](\d{2,4})\b")


def parse_amount(text):
    """'Rp 25.000,00' / '1,591,600' / '40,000.' -> integer rupiah."""
    s = text.strip().rstrip(".,")
    s = re.sub(r"[Rr][Pp]\.?", "", s)
    s = re.sub(r"[.,]\d{2}$", "", s)
    digits = re.sub(r"\D", "", s)
    return int(digits) if digits else None


def find_total(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    candidates = []
    for i, line in enumerate(lines):
        low = line.lower()
        if "total" not in low and "jumlah" not in low:
            continue
        if re.search(r"sub\s*-?\s*total|qty|item|disc", low):
            continue
        nums = NUM.findall(line)
        if not nums and i + 1 < len(lines):
            nums = NUM.findall(lines[i + 1])
        if nums:
            val = parse_amount(nums[-1])
            if val:
                candidates.append(val)
    return candidates[-1] if candidates else None


def find_date(text):
    m = DATE.search(text)
    if not m:
        return None
    d, mo, y = m.groups()
    y = "20" + y if len(y) == 2 else y
    return f"{y}-{int(mo):02d}-{int(d):02d}"


def find_store(text):
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return None