"""Профилирование cProfile. Использование:
python src/profile_run.py before
python src/profile_run.py after
"""
import cProfile
import pstats
import sys
import time
sys.path.insert(0, "src")

name = sys.argv[1]
module = __import__(f"pipeline_{name}")

start = time.perf_counter()
profiler = cProfile.Profile()
profiler.runcall(module.main)
elapsed = time.perf_counter() - start
print(f"\n=== Версия «{name}»: {elapsed:.3f} с ===")
pstats.Stats(profiler).sort_stats("cumulative").print_stats(12)
