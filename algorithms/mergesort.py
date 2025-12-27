def mergesort(arr):
    # Eğer listenin uzunluğu 1 veya 0 ise zaten sıralıdır
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    # Sol ve sağ yarıları rekürsif olarak sıralıyoruz
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])

    # İki sıralı listeyi birleştiriyoruz
    return merge(left, right)


def merge(left, right):
    merged = []
    i = j = 0

    # Her iki listeyi dolaşarak küçük olanı merged listesine ekle
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Sol listede eleman kaldıysa hepsini ekle
    while i < len(left):
        merged.append(left[i])
        i += 1

    # Sağ listede eleman kaldıysa hepsini ekle
    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged

