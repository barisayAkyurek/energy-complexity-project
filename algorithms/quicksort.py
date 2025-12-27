def quicksort(arr):
    """
    QuickSort ana fonksiyonu: yeni bir liste döndürür.
    """
    arr_copy = arr.copy()
    _quicksort(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy


def _quicksort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)
        _quicksort(arr, low, pivot_index - 1)
        _quicksort(arr, pivot_index + 1, high)


def partition(arr, low, high):
    """
    Pivot olarak dizinin son elemanını seçiyoruz.
    Bu en klasik QuickSort yaklaşımıdır.
    """
    pivot = arr[high]
    i = low - 1  # daha küçük elemanların son indeksini tutar

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # Pivot'u doğru pozisyona yerleştir
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1

