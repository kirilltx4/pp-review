"""Замер пиковой памяти (tracemalloc). Использование:
python src/memory_run.py before
python src/memory_run.py after
"""
import sys
import tracemalloc
sys.path.insert(0, "src")

name = sys.argv[1]
module = __import__(f"pipeline_{name}")

tracemalloc.start()
module.main()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"\nВерсия «{name}»: пик памяти {peak / 1024 / 1024:.1f} МБ")
