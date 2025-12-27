# experiments/sorting_experiments.py

import csv
from pathlib import Path

from algorithms.mergesort import mergesort
from algorithms.quicksort import quicksort
from experiments.input_generator import generate_random_array
from experiments.measurement import measure_all


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_FILE = PROJECT_ROOT / "results" / "raw" / "sorting_results.csv"


def run_sorting_experiments():

    algorithms = [
        ("MergeSort", mergesort),
        ("QuickSort", quicksort),
    ]

    # Düşük, Orta, Yüksek boyutlar
    sizes = [
        ("low", 10_000),
        ("medium", 50_000),
        ("high", 100_000),
        ("ultra", 200_000),
        ("extreme", 500_000),
        ("max", 1_000_000)
    ]

    num_runs = 5

    # results/raw
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Dosya daha önce yoksa başlık satırını yaz
    write_header = not RESULTS_FILE.exists()

    with RESULTS_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if write_header:
            writer.writerow([
                "algorithm",
                "input_type",
                "input_size_label",
                "n",
                "run_id",
                "time_sec",
                "cpu_percent_before",
                "cpu_percent_after",
                "rss_memory_before_bytes",
                "rss_memory_after_bytes",
                "emissions_kg_co2",
                "io_read_bytes_delta",
                "io_write_bytes_delta",
            ])

        # Deney döngüsü
        for size_label, n in sizes:
            for alg_name, alg_func in algorithms:
                for run_id in range(1, num_runs + 1):
                    arr = generate_random_array(n)

                    metrics, _ = measure_all(alg_func, arr)

                    row = [
                        alg_name,
                        "random",
                        size_label,
                        n,
                        run_id,
                        metrics["time_sec"],
                        metrics["cpu_percent_before"],
                        metrics["cpu_percent_after"],
                        metrics["rss_memory_before_bytes"],
                        metrics["rss_memory_after_bytes"],
                        metrics["emissions_kg_co2"],
                        metrics.get("io_read_bytes_delta", ""),
                        metrics.get("io_write_bytes_delta", ""),
                    ]
                    writer.writerow(row)

                    print(f"Tamamlandı: alg={alg_name}, size={size_label} (n={n}), run={run_id}")


if __name__ == "__main__":
    run_sorting_experiments()
