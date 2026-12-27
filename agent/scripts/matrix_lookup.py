#!/usr/bin/env python3
"""matrix_lookup.py — детерминированный доступ к матрице противоречий ТРИЗ.

Использование:
  python3 matrix_lookup.py 9 19          # принципы на пару improving=9 worsening=19
  python3 matrix_lookup.py 9 19 --json   # то же в JSON
  python3 matrix_lookup.py --find speed  # найти параметр по имени (регистронезависимо)
  python3 matrix_lookup.py --principle 15  # определение принципа с подпринципами
  python3 matrix_lookup.py --list        # все 39 параметров
  python3 matrix_lookup.py 3 14 --m2003  # Matrix 2003 (48 параметров, ОТДЕЛЬНЫЙ набор)
  python3 matrix_lookup.py --list --m2003   # все 48 параметров Matrix 2003
  python3 matrix_lookup.py --find precision --m2003

Матрица симметрична: если пара (a,b) не найдена, проверяется (b,a).
--m2003: источник Matrix 2003 — ДРУГОЙ набор параметров (48) и другая таблица;
номера 1..39 там имеют другие значения, смешивать с матрицей Альтшуллера нельзя.
Если пары нет в курируемом сабсете — печатает пусто и подсказку (код выхода 2).
"""
import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "knowledge"
PARAMS_F = BASE / "39_parameters.yaml"
PRINC_F = BASE / "40_principles.yaml"
MATRIX_F = BASE / "contradiction_matrix.csv"
# второй источник — включается ТОЛЬКО флагом --m2003 (наборы параметров разные, не смешивать)
# Данные Matrix 2003: truinorva/triz-skills @ 11cdf71, technical-triz/skills/contradiction-solver/references
# (MIT; Jens Traeger) — атрибуция в knowledge/THIRD_PARTY.md
SOURCES = {
    "altshuller": {"params": PARAMS_F, "matrix": MATRIX_F, "label": "Альтшуллер 39×39"},
    "m2003": {"params": BASE / "matrix_2003_parameters.yaml",
              "matrix": BASE / "matrix_2003.csv", "label": "Matrix 2003 48×48"},
}
ACTIVE = SOURCES["altshuller"]


def load_params():
    try:
        import yaml
        data = yaml.safe_load(ACTIVE["params"].read_text(encoding="utf-8"))
        return {p["id"]: p for p in data["parameters"]}
    except ImportError:
        # минимальный парсер нужных полей (без PyYAML)
        params = {}
        pid = None
        for line in PARAMS_F.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if s.startswith("- id:"):
                pid = int(s.split(":", 1)[1])
                params[pid] = {"id": pid}
            elif pid and s.startswith("name:"):
                params[pid]["name"] = s.split(":", 1)[1].strip()
            elif pid and s.startswith("description:"):
                params[pid]["description"] = s.split(":", 1)[1].strip()
        return params


def load_principles():
    text = PRINC_F.read_text(encoding="utf-8")
    try:
        import yaml
        data = yaml.safe_load(text)
        return {p["id"]: p for p in data["principles"]}
    except ImportError:
        out = {}
        pid = None
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("- id:"):
                pid = int(s.split(":", 1)[1])
                out[pid] = {"id": pid}
            elif pid and s.startswith("name:"):
                out[pid]["name"] = s.split(":", 1)[1].strip()
            elif pid and s.startswith("description:"):
                out[pid]["description"] = s.split(":", 1)[1].strip()
        return out


def load_matrix():
    m = {}
    with open(ACTIVE["matrix"], newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            a = int(row["improving_parameter"])
            b = int(row["worsening_parameter"])
            seen, pr = set(), []
            for x in row["recommended_principles"].split(";"):
                x = x.strip()
                if not x:
                    continue
                n = int(x)
                if n not in seen:
                    seen.add(n)
                    pr.append(n)
            m[(a, b)] = pr
            if (b, a) not in m:      # каноническая матрица асимметрична:
                m[(b, a)] = pr       # зеркалим ТОЛЬКО отсутствующие пары
    return m


def main():
    global ACTIVE
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    if "--m2003" in args:
        ACTIVE = SOURCES["m2003"]
        args = [a for a in args if a != "--m2003"]
        if not args:
            print(__doc__)
            return 1

    if args[0] == "--list":
        for pid, p in sorted(load_params().items()):
            print(f"{pid:>2}  {p.get('name','?')}")
        return 0

    if args[0] == "--find":
        q = args[1].lower()
        found = [(i, p) for i, p in sorted(load_params().items())
                 if q in p.get("name", "").lower() or q in p.get("description", "").lower()
                 or q in p.get("name_ru", "").lower() or q in p.get("description_ru", "").lower()]
        if not found:
            print(f"не найдено: {q}")
            return 2
        for i, p in found:
            ru = f" / {p['name_ru']}" if p.get("name_ru") else ""
            print(f"{i:>2}  {p.get('name')}{ru} — {p.get('description','')}")
        return 0

    if args[0] == "--principle":
        n = int(args[1])
        pr = load_principles().get(n)
        if not pr:
            print(f"принцип {n} не найден (1..40)")
            return 2
        print(json.dumps(pr, ensure_ascii=False, indent=1))
        return 0

    # пара параметров
    try:
        a, b = int(args[0]), int(args[1])
    except (IndexError, ValueError):
        print("нужно: matrix_lookup.py <improving> <worsening> [--m2003] | --find <q> [--m2003] | "
              "--list [--m2003] | --principle N")
        return 1
    as_json = "--json" in args

    params, matrix = load_params(), load_matrix()
    if a not in params or b not in params:
        hi = max(params)
        print(f"параметры должны быть из 1..{hi} для источника «{ACTIVE['label']}»")
        return 2
    pr = matrix.get((a, b)) or matrix.get((b, a))
    if not pr:
        msg = (f"пара ({a}, {b}) отсутствует в курируемой матрице; "
               f"МАТРИЦА НЕ СОДЕРЖИТ ПАРУ — это НЕ рекомендация матрицы. Принципы-кандидаты"
               f" только по частоте (слабый fallback): 1, 2, 10, 15, 35. Сначала проверь разделения ФП"
               f" (knowledge/separation_principles.md); при [приближение] — --m2003 вторым мнением.")
        print(json.dumps({"improving": a, "worsening": b, "principles": []},
                         ensure_ascii=False) if as_json else msg)
        return 2

    if as_json:
        print(json.dumps({
            "source": ACTIVE["label"],
            "improving": {"id": a, "name": params[a].get("name")},
            "worsening": {"id": b, "name": params[b].get("name")},
            "principles": [{"id": n, "name": load_principles().get(n, {}).get("name")} for n in pr],
        }, ensure_ascii=False, indent=1))
    else:
        print(f"[{ACTIVE['label']}] improving {a} ({params[a].get('name')}) × "
              f"worsening {b} ({params[b].get('name')})")
        print("рекомендованные принципы: " + ", ".join(
            f"№{n} {load_principles().get(n, {}).get('name', '?')}" for n in pr))
    return 0


if __name__ == "__main__":
    sys.exit(main())
