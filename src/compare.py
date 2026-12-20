"""Сравнение результатов «до» и «после». Запуск из корня проекта:
python src/compare.py
"""
import sys
sys.path.insert(0, "src")
import pipeline_before as b
import pipeline_after as a

rows = b.load_rows(b.FILE)
for f in (b.clean_income, b.clean_house_age, b.clean_rooms, b.clean_population):
    f(rows)

df, _ = a.clean_data(a.load_data())
df = a.add_categories(df)

print("Среднее дохода до :", b.stats_income(rows)["mean"])
print("Среднее дохода после:", df["MedInc"].mean())
print("Строк в регионах до :", sum(v["count"] for v in b.aggregate_by_region(rows).values()))
print("Строк в регионах после:", sum(v["count"] for v in a.aggregate(df, "region").values()))
print("Медиана возраста до :", b.stats_age(rows)["median"])
print("Медиана возраста после:", df["HouseAge"].median())
