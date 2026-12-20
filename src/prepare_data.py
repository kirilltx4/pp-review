"""Подготовка датасета California Housing (20 640 строк) в CSV.

В исходных данных нет пропусков, поэтому для демонстрации обработки NaN
в фиксированных позициях (seed=42) искусственно удаляется 3 % значений
в четырёх столбцах. Об этом нужно указать в отчёте.
"""
import sys
import numpy as np
from sklearn.datasets import fetch_california_housing


def main(path="data/housing.csv"):
    df = fetch_california_housing(as_frame=True).frame
    rng = np.random.default_rng(42)
    for col in ["MedInc", "HouseAge", "AveRooms", "Population"]:
        mask = rng.random(len(df)) < 0.03
        df.loc[mask, col] = np.nan
    df.to_csv(path, index=False)
    print(f"Сохранено {len(df)} строк в {path}")


if __name__ == "__main__":
    main(*sys.argv[1:])
