"""Построение графиков «До/После». Значения подставить из своих замеров.
Запуск: python src/make_charts.py  (результат: charts/*.png)
"""
import os
import matplotlib.pyplot as plt

# --- ВПИШИ СВОИ ЗНАЧЕНИЯ (из radon cc, cProfile, tracemalloc) ---
CC_BEFORE = {
    "price_category": 14,
    "clean_income": 6,
    "clean_house_age": 6,
    "clean_rooms": 6,
    "clean_population": 6,
    "load_rows": 5,
    "region_of": 4,
    "aggregate_by_region": 4,
    "aggregate_by_category": 4,
    "stats_income": 3,
    "stats_price": 3,
    "stats_age": 3,
    "main": 1,
}
CC_AFTER = {
    "clean_data": 2,
    "load_data": 1,
    "clean_column": 1,
    "add_categories": 1,
    "aggregate": 1,
    "describe": 1,
    "main": 1,
}
TIME = (0.173, 0.043)
MEMORY = (10.1, 7.5)
# ----------------------------------------------------------------

os.makedirs("charts", exist_ok=True)


def barh(data, title, path, color):
    plt.figure(figsize=(7, 4.5))
    plt.barh(list(data), list(data.values()), color=color)
    plt.axvline(10, color="red", ls="--", label="порог Quality Gate (CC = 10)")
    plt.xlabel("Цикломатическая сложность")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


def compare(before, after, title, ylabel, path):
    plt.figure(figsize=(5, 4))
    bars = plt.bar(["До", "После"], [before, after], color=["#C0392B", "#27AE60"])
    plt.bar_label(bars, fmt="%.2f")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()


barh(CC_BEFORE, "Цикломатическая сложность функций: до", "charts/cc_before.png", "#C0392B")
barh(CC_AFTER, "Цикломатическая сложность функций: после", "charts/cc_after.png", "#27AE60")
compare(*TIME, "Время выполнения", "секунды", "charts/time.png")
compare(*MEMORY, "Пиковая память", "МБ", "charts/memory.png")
print("Графики сохранены в папку charts/")
