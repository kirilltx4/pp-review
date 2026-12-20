"""Анализ набора California Housing. ВЕРСИЯ «ПОСЛЕ» рефакторинга.

Устранено дублирование (DRY), исправлены логические ошибки,
циклы заменены векторизированными операциями pandas.
"""
import pandas as pd

FILE = "data/housing.csv"

# Допустимые верхние границы значений (аномалии обрезаются)
LIMITS = {"MedInc": 15, "HouseAge": 52, "AveRooms": 20, "Population": 10000}
PRICE_BINS = [0, 1, 2, 3.5, 5, float("inf")]
PRICE_LABELS = ["бюджет", "средний", "комфорт", "премиум", "элита"]


def load_data(path=FILE):
    """Загружает CSV в DataFrame."""
    return pd.read_csv(path)


def clean_column(series, upper):
    """Заполняет пропуски средним по валидным значениям, обрезает аномалии.

    Возвращает очищенный столбец и число исправленных значений.
    """
    mean = series.mean()  # NaN пропускаются автоматически
    fixed = int(series.isna().sum() + (series > upper).sum())
    return series.fillna(mean).clip(upper=upper), fixed


def clean_data(df):
    """Очищает все столбцы из LIMITS."""
    df = df.copy()
    report = {}
    for col, upper in LIMITS.items():
        df[col], report[col] = clean_column(df[col], upper)
    return df, report


def add_categories(df):
    """Добавляет ценовую категорию и регион."""
    df = df.copy()
    df["category"] = pd.cut(df["MedHouseVal"], PRICE_BINS,
                            labels=PRICE_LABELS, right=False)
    ns = (df["Latitude"] > 36).map({True: "север", False: "юг"})
    ew = (df["Longitude"] > -120).map({True: "восток", False: "запад"})
    df["region"] = ns + "-" + ew
    return df


def aggregate(df, key):
    """Агрегирует цену и доход по ключу; результат — словарь словарей."""
    grouped = df.groupby(key, observed=True).agg(
        count=("MedHouseVal", "size"),
        avg_price=("MedHouseVal", "mean"),
        avg_income=("MedInc", "mean"),
    )
    return grouped.to_dict("index")


def describe(df, columns):
    """Среднее, медиана и стандартное отклонение (выборочное) по столбцам."""
    stats = df[columns].agg(["mean", "median", "std"])
    return stats.to_dict()


def main():
    df, report = clean_data(load_data())
    df = add_categories(df)
    print("Строк:", len(df))
    print("Исправлено:", report)
    print("Регионы:", aggregate(df, "region"))
    print("Категории:", aggregate(df, "category"))
    print("Статистика:", describe(df, ["MedInc", "MedHouseVal", "HouseAge"]))


if __name__ == "__main__":
    main()
