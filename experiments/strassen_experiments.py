# experiments/strassen_experiments.py

import csv
from pathlib import Path

from algorithms.strassen import matmul_classic, matmul_strassen
from experiments.input_generator import generate_random_matrix
from experiments.measurement import measure_all

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_FILE = PROJECT_ROOT / "results" / "raw" / "matmul_results.csv"


def run_matmul_experiments():

    algorithms = [
        ("ClassicMatMul", matmul_classic),
        ("StrassenMatMul", matmul_strassen),
    ]

    # Düşük - Orta - Yüksek matris boyutları

    sizes = [
        ("low", 128),
        ("medium", 256),
        ("high", 512),
        ("extreme", 1024)
    ]

    num_runs = 3

    # Klasör yoksa oluştur
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    # CSV başlık
    write_header = not RESULTS_FILE.exists()

    with RESULTS_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if write_header:
            writer.writerow([
                "algorithm",
                "size_label",
                "n",
                "run_id",
                "time_sec",
                "cpu_percent_before",
                "cpu_percent_after",
                "rss_memory_before_bytes",
                "rss_memory_after_bytes",
                "emissions_kg_co2",
                "io_read_bytes_delta",
                "io_write_bytes_delta"
            ])

        # Deney döngüsü
        for size_label, n in sizes:
            for alg_name, alg_func in algorithms:
                for run_id in range(1, num_runs + 1):
                    A = generate_random_matrix(n)
                    B = generate_random_matrix(n)

                    metrics, _ = measure_all(alg_func, A, B)

                    row = [
                        alg_name,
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

                    print(f"Done: alg={alg_name}, size={size_label}, n={n}, run={run_id}")


if __name__ == "__main__":
    run_matmul_experiments()
