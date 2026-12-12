import argparse
import csv
import math
import random
import time
from collections import defaultdict
from pathlib import Path

from knapsack import backtracking, brute_force, greedy, memoization, tabulation, Item


def make_items(n, kind, rng):
    if kind not in {"independent", "strongly_related"}:
        raise ValueError(f"unknown data type: {kind}")
    items = []
    for i in range(n):
        weight = rng.randint(1, 100)
        value = weight + 10 if kind == "strongly_related" else rng.randint(1, 1000)
        items.append(Item(str(i), weight, value))
    return items


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repetitions", type=int, default=5)
    parser.add_argument("--output", default="results")
    args = parser.parse_args()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    if args.repetitions < 5:
        parser.error("--repetitions en az 5 olmalıdır")
    capacities = [1000, 2500, 5000, 10000]
    cases = [(20, {"brute_force"}), (50, {"backtracking"})]
    cases.extend((n, {"greedy", "memoization", "tabulation"}) for n in [100, 250, 500, 1000])
    rng = random.Random(20261207)
    algorithms = {"brute_force": brute_force, "greedy": greedy, "backtracking": backtracking, "memoization": memoization, "tabulation": tabulation}
    measurement_fields = ["type", "n", "W", "repeat", "algorithm", "status", "seconds", "value", "weight", "greedy_gap_percent"]
    aggregates = defaultdict(lambda: [0.0, 0])
    measurement_count = 0
    with (out / "measurements.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=measurement_fields)
        writer.writeheader()
        for kind in ("independent", "strongly_related"):
            for n, planned_algorithms in cases:
                for capacity in capacities:
                    for repetition in range(args.repetitions):
                        items = make_items(n, kind, rng)
                        optimum = tabulation(items, capacity).value
                        for name, method in algorithms.items():
                            applicable = name in planned_algorithms
                            row = {"type": kind, "n": n, "W": capacity, "repeat": repetition + 1, "algorithm": name,
                                   "status": "not_applied" if not applicable else "completed", "seconds": "", "value": "", "weight": "", "greedy_gap_percent": ""}
                            if applicable:
                                start = time.perf_counter()
                                result = method(items, capacity)
                                elapsed = time.perf_counter() - start
                                gap = 100 * (optimum - result.value) / optimum if optimum else 0.0
                                row.update(seconds=elapsed, value=result.value, weight=result.weight,
                                           greedy_gap_percent=gap if name == "greedy" else "")
                                aggregates[(kind, n, capacity, name)][0] += elapsed
                                aggregates[(kind, n, capacity, name)][1] += 1
                            writer.writerow(row)
                            f.flush()
                            measurement_count += 1
    ratio_fields = ["type", "n", "W", "algorithm", "average_seconds", "theoretical_function", "theoretical_value", "seconds_per_theoretical", "seconds_per_n_theoretical"]
    with (out / "theoretical_ratios.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ratio_fields)
        writer.writeheader()
        for (kind, n, capacity, algorithm), (total, count) in sorted(aggregates.items()):
            if algorithm in {"brute_force", "backtracking"}:
                function_name, theoretical = "2^n", 2 ** n
            elif algorithm in {"memoization", "tabulation"}:
                function_name, theoretical = "nW", n * capacity
            else:
                function_name, theoretical = "n log2(n)", n * math.log2(n)
            average = total / count
            writer.writerow({"type": kind, "n": n, "W": capacity, "algorithm": algorithm,
                             "average_seconds": average, "theoretical_function": function_name,
                             "theoretical_value": theoretical, "seconds_per_theoretical": average / theoretical,
                             "seconds_per_n_theoretical": average / (n * theoretical)})
    print(f"{measurement_count} ölçüm {out / 'measurements.csv'} dosyasına yazıldı.")
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        for kind in ("independent", "strongly_related"):
            for algorithm in ("brute_force", "greedy", "backtracking", "memoization", "tabulation"):
                for capacity in capacities:
                    selected = [(n, total / count) for (data_type, n, w, name), (total, count) in aggregates.items()
                                if data_type == kind and w == capacity and name == algorithm]
                    if selected:
                        selected.sort()
                        plt.plot([x[0] for x in selected], [x[1] for x in selected], "o-", label=f"{algorithm}, W={capacity}")
            plt.yscale("log"); plt.xlabel("n (nesne sayısı)"); plt.ylabel("Ortalama çalışma süresi (s)"); plt.title(f"{kind} verileri"); plt.legend(); plt.tight_layout(); plt.savefig(out / f"time_{kind}.png"); plt.close()
    except ImportError:
        print("matplotlib yok; CSV üretildi, grafik atlandı.")


if __name__ == "__main__":
    main()
