"""
Bu dosya, projede kullanılan sıralama ve matris çarpımı algoritmalarının
doğru çalıştığını ve ölçüm altyapısının (zaman, bellek, enerji ölçümleri)
sağlıklı şekilde işlediğini doğrulamak amacıyla oluşturulmuştur.

Bu dosyada üretilen çıktılar, nihai deney sonuçlarına ve raporda sunulan
tablo ve grafiklere dahil edilmemiştir.
"""

from algorithms.mergesort import mergesort
from algorithms.quicksort import quicksort
from experiments.input_generator import generate_random_array, generate_random_matrix
from experiments.measurement import measure_time, measure_all
from algorithms.strassen import matmul_classic, matmul_strassen


def test_basic():
    arr = generate_random_array(10)
    t1, r1 = measure_time(mergesort, arr.copy())
    t2, r2 = measure_time(quicksort, arr.copy())

    print("\n--- Basic Sort Test ---")
    print("Array:", arr)
    print("MergeSort time:", t1)
    print("QuickSort time:", t2)


def test_matrix():
    A = generate_random_matrix(2)
    B = generate_random_matrix(2)

    print("\n--- Matrix Multiplication Test ---")
    print("A:", A)
    print("B:", B)

    C1 = matmul_classic(A, B)
    C2 = matmul_strassen(A, B)

    print("Classic:", C1)
    print("Strassen:", C2)

def test_energy_on_sorting():
    print("\n--- Energy Measurement Test (Sorting) ---")
    n = 100000  
    arr = generate_random_array(n)

    # MergeSort için ölçüm
    metrics_merge, _ = measure_all(mergesort, arr.copy())
    print("\nMergeSort metrics:")
    for k, v in metrics_merge.items():
        print(f"  {k}: {v}")

    # QuickSort için ölçüm
    metrics_quick, _ = measure_all(quicksort, arr.copy())
    print("\nQuickSort metrics:")
    for k, v in metrics_quick.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    test_basic()
    test_matrix()
    test_energy_on_sorting()