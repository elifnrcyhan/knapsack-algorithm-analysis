import argparse
import csv
import random
import time
from collections import defaultdict
from pathlib import Path

from knapsack import backtracking, brute_force, greedy, memoization, tabulation, Item


def make_items(n, kind, rng):
    items = []
    for i in range(n):
        weight = rng.randint(1, 100)
        value = weight + 10 if kind == "strongly_related" else rng.randint(1, 1000)
        items.append(Item(str(i), weight, value))
    return items


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--repetitions", type=int, default=5)
    parser.add_argument("--output", default="results")
    args = parser.parse_args()
    out = Path(args.output)
    out.mkdir(exist_ok=True)
    if args.quick or not args.full:
        sizes, capacities = [10, 15, 20], [100, 250]
    else:
        sizes, capacities = [10, 15, 20, 25, 50, 100, 250, 500, 1000], [1000, 2500, 5000, 10000]
    rows = []
    rng = random.Random(20261207)
    algorithms = {"brute_force": brute_force, "greedy": greedy, "backtracking": backtracking, "memoization": memoization, "tabulation": tabulation}
    for kind in ("independent", "strongly_related"):
        for n in sizes:
            if n <= 25:
                methods = algorithms
            elif n <= 50:
                methods = {"greedy": greedy, "backtracking": backtracking, "memoization": memoization, "tabulation": tabulation}
            else:
                methods = {"greedy": greedy, "memoization": memoization, "tabulation": tabulation}
            for capacity in capacities:
                for repetition in range(args.repetitions):
                    items = make_items(n, kind, rng)
                    optimum = tabulation(items, capacity).value
                    for name, method in methods.items():
                        start = time.perf_counter()
                        result = method(items, capacity)
                        elapsed = time.perf_counter() - start
                        rows.append({"type": kind, "n": n, "W": capacity, "repeat": repetition, "algorithm": name, "seconds": elapsed, "value": result.value, "greedy_gap_percent": 100 * (optimum - result.value) / optimum if optimum else 0})
    with (out / "measurements.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    print(f"{len(rows)} ölçüm {out / 'measurements.csv'} dosyasına yazıldı.")
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        for kind in ("independent", "strongly_related"):
            for algorithm in ("brute_force", "greedy", "backtracking", "memoization", "tabulation"):
                selected = [r for r in rows if r["type"] == kind and r["algorithm"] == algorithm]
                if selected:
                    grouped = defaultdict(list)
                    for row in selected:
                        grouped[row["n"]].append(float(row["seconds"]))
                    ns = sorted(grouped)
                    means = [sum(grouped[n]) / len(grouped[n]) for n in ns]
                    plt.plot(ns, means, "o-", label=algorithm)
            plt.yscale("log"); plt.xlabel("n"); plt.ylabel("Süre (s)"); plt.title(kind); plt.legend(); plt.tight_layout(); plt.savefig(out / f"time_{kind}.png"); plt.close()
    except ImportError:
        print("matplotlib yok; CSV üretildi, grafik atlandı.")


if __name__ == "__main__":
    main()
