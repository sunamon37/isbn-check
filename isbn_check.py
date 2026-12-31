#!/usr/bin/env python3
"""ISBN-13のチェックデジットを点検する。"""
import sys


def normalize(raw):
    return raw.replace("-", "").replace(" ", "").strip()


def check_digit(first12):
    total = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(first12))
    return str((10 - total % 10) % 10)


def validate(raw):
    digits = normalize(raw)
    if len(digits) != 13:
        return False, f"13桁ではありません（{len(digits)}桁）: {raw}"
    if not digits.isdigit():
        return False, f"数字以外を含んでいます: {raw}"
    expected = check_digit(digits[:12])
    if digits[12] != expected:
        return False, f"チェックデジットが合いません（期待値 {expected}）: {raw}"
    warn = "" if digits[:3] in ("978", "979") else "（警告: 978/979で始まっていません）"
    return True, f"OK {digits}{warn}"


def main(argv):
    if len(argv) < 2:
        print("使い方: python3 isbn_check.py <ISBN> [<ISBN> ...]")
        return 2
    ok = True
    for raw in argv[1:]:
        good, message = validate(raw)
        print(message)
        ok = ok and good
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
