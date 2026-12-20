"""Поиск дубликатов кода внутри файла (аналог детектора copy-paste).

Строки нормализуются: строковые литералы заменяются на S, числа на N,
поэтому функции, отличающиеся только именем столбца и порогом, считаются
дубликатами. Дубликатом считается последовательность из MIN_LINES и более
одинаковых нормализованных строк, встречающаяся в двух и более местах.

Использование: python src/find_duplicates.py src/pipeline_before.py
"""
import re
import sys
from collections import defaultdict

MIN_LINES = 5


def normalize(line):
    line = line.strip()
    line = re.sub(r"\"[^\"]*\"|'[^']*'", "S", line)
    line = re.sub(r"\b\d+(\.\d+)?\b", "N", line)
    return line


def load(path):
    with open(path, encoding="utf-8") as f:
        raw = f.read().splitlines()
    return [(i + 1, normalize(t)) for i, t in enumerate(raw)
            if t.strip() and not t.strip().startswith(("#", '"""'))]


def find(lines):
    windows = defaultdict(list)
    for i in range(len(lines) - MIN_LINES + 1):
        key = tuple(t for _, t in lines[i:i + MIN_LINES])
        windows[key].append(i)
    dup = set()
    groups = []
    for key, starts in windows.items():
        if len(starts) > 1:
            groups.append(starts)
            for s in starts:
                dup.update(range(s, s + MIN_LINES))
    return dup, groups


def main(path):
    lines = load(path)
    dup, groups = find(lines)
    print(f"Файл: {path}")
    print(f"Значимых строк: {len(lines)}")
    print(f"Строк в дубликатах: {len(dup)} ({100 * len(dup) / len(lines):.1f} %)")
    shown = set()
    printed = 0
    for starts in groups:
        first = tuple(lines[s][0] for s in starts)
        if any(abs(a - b) < MIN_LINES for a in first for b in shown):
            continue
        shown.update(first)
        printed += 1
        print("Повтор фрагмента в строках файла:", ", ".join(str(n) for n in first))
    print(f"Групп повторяющихся фрагментов: {printed}")


if __name__ == "__main__":
    main(sys.argv[1])
