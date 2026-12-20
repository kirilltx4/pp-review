"""Анализ набора California Housing. ВЕРСИЯ «ДО» рефакторинга.

Код намеренно написан с нарушением DRY и содержит скрытые логические ошибки
(перечень ошибок приведён в docs/BUGS.md).
"""
import csv
import math

FILE = "data/housing.csv"


def load_rows(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            row = {}
            for k, v in r.items():
                if v == "" or v is None:
                    row[k] = None
                else:
                    row[k] = float(v)
            rows.append(row)
    return rows


def clean_income(rows):
    total = 0
    for r in rows:
        if r["MedInc"] is not None:
            total += r["MedInc"]
    mean = total / len(rows)
    fixed = 0
    for r in rows:
        if r["MedInc"] is None:
            r["MedInc"] = mean
            fixed += 1
        elif r["MedInc"] > 15:
            r["MedInc"] = 15
            fixed += 1
    return fixed


def clean_house_age(rows):
    total = 0
    for r in rows:
        if r["HouseAge"] is not None:
            total += r["HouseAge"]
    mean = total / len(rows)
    fixed = 0
    for r in rows:
        if r["HouseAge"] is None:
            r["HouseAge"] = mean
            fixed += 1
        elif r["HouseAge"] > 52:
            r["HouseAge"] = 52
            fixed += 1
    return fixed


def clean_rooms(rows):
    total = 0
    for r in rows:
        if r["AveRooms"] is not None:
            total += r["AveRooms"]
    mean = total / len(rows)
    fixed = 0
    for r in rows:
        if r["AveRooms"] is None:
            r["AveRooms"] = mean
            fixed += 1
        elif r["AveRooms"] > 20:
            r["AveRooms"] = 20
            fixed += 1
    return fixed


def clean_population(rows):
    total = 0
    for r in rows:
        if r["Population"] is not None:
            total += r["Population"]
    mean = total / len(rows)
    fixed = 0
    for r in rows:
        if r["Population"] is None:
            r["Population"] = mean
            fixed += 1
        elif r["Population"] > 10000:
            r["Population"] = 10000
            fixed += 1
    return fixed


def price_category(row):
    p = row["MedHouseVal"]
    inc = row["MedInc"]
    age = row["HouseAge"]
    if p < 1:
        if inc < 3:
            cat = "бюджет-низкий доход"
        elif inc < 6:
            cat = "бюджет-средний доход"
        else:
            cat = "бюджет-высокий доход"
    elif p < 2:
        if age < 15:
            cat = "средний-новый"
        elif age < 35:
            cat = "средний-зрелый"
        else:
            cat = "средний-старый"
    elif p < 3.5:
        if inc < 4:
            cat = "комфорт-низкий доход"
        elif inc < 8:
            cat = "комфорт-средний доход"
        else:
            cat = "комфорт-высокий доход"
    elif p > 3.5 and p < 5:
        if age < 15:
            cat = "премиум-новый"
        elif age < 35:
            cat = "премиум-зрелый"
        else:
            cat = "премиум-старый"
    else:
        cat = "элита"
    return cat


def region_of(row):
    if row["Latitude"] > 36:
        if row["Longitude"] > -120:
            return "север-восток"
        else:
            return "север-запад"
    else:
        if row["Longitude"] > -120:
            return "юг-восток"
        else:
            return "юг-запад"


def aggregate_by_region(rows):
    groups = {}
    for i in range(len(rows) - 1):
        r = rows[i]
        reg = region_of(r)
        if reg not in groups:
            groups[reg] = {"count": 0, "price_sum": 0, "income_sum": 0}
        groups[reg]["count"] += 1
        groups[reg]["price_sum"] += r["MedHouseVal"]
        groups[reg]["income_sum"] += r["MedInc"]
    result = {}
    for reg in groups:
        g = groups[reg]
        result[reg] = {
            "count": g["count"],
            "avg_price": g["price_sum"] / g["count"],
            "avg_income": g["income_sum"] / g["count"],
        }
    return result


def aggregate_by_category(rows):
    groups = {}
    for r in rows:
        cat = price_category(r)
        if cat not in groups:
            groups[cat] = []
        groups[cat].append(r["MedHouseVal"])
    result = {}
    for cat in groups:
        result[cat] = {"count": len(groups[cat]), "avg_price": sum(groups[cat]) / len(groups[cat])}
    return result


def stats_income(rows):
    vals = [r["MedInc"] for r in rows]
    mean = sum(vals) / len(vals)
    s = sorted(vals)
    median = s[len(s) // 2]
    var = 0
    for v in vals:
        var += (v - mean) ** 2
    std = math.sqrt(var / len(vals))
    return {"mean": mean, "median": median, "std": std}


def stats_price(rows):
    vals = [r["MedHouseVal"] for r in rows]
    mean = sum(vals) / len(vals)
    s = sorted(vals)
    median = s[len(s) // 2]
    var = 0
    for v in vals:
        var += (v - mean) ** 2
    std = math.sqrt(var / (len(vals) - 1))
    return {"mean": mean, "median": median, "std": std}


def stats_age(rows):
    vals = [r["HouseAge"] for r in rows]
    mean = sum(vals) / len(vals)
    s = sorted(vals)
    median = s[len(s) // 2]
    var = 0
    for v in vals:
        var += (v - mean) ** 2
    std = math.sqrt(var / len(vals))
    return {"mean": mean, "median": median, "std": std}


def main():
    rows = load_rows(FILE)
    print("Строк:", len(rows))
    print("Исправлено:", clean_income(rows), clean_house_age(rows),
          clean_rooms(rows), clean_population(rows))
    print("Регионы:", aggregate_by_region(rows))
    print("Категории:", aggregate_by_category(rows))
    print("Доход:", stats_income(rows))
    print("Цена:", stats_price(rows))
    print("Возраст:", stats_age(rows))


if __name__ == "__main__":
    main()
