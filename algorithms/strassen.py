def matmul_classic(A, B):
    """
    Klasik O(n^3) matris çarpımı
    """
    n = len(A)
    C = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C


def add_matrix(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def subtract_matrix(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def split_matrix(A):
    n = len(A)
    mid = n // 2

    A11 = [row[:mid] for row in A[:mid]]
    A12 = [row[mid:] for row in A[:mid]]
    A21 = [row[:mid] for row in A[mid:]]
    A22 = [row[mid:] for row in A[mid:]]

    return A11, A12, A21, A22


def matmul_strassen(A, B):
    n = len(A)

    # Çok küçük boyutlarda klasik yöntem
    if n <= 2:
        return matmul_classic(A, B)

    # Matrisleri böl
    A11, A12, A21, A22 = split_matrix(A)
    B11, B12, B21, B22 = split_matrix(B)

    # Strassen'ın 7 ara matrisi
    M1 = matmul_strassen(add_matrix(A11, A22), add_matrix(B11, B22))
    M2 = matmul_strassen(add_matrix(A21, A22), B11)
    M3 = matmul_strassen(A11, subtract_matrix(B12, B22))
    M4 = matmul_strassen(A22, subtract_matrix(B21, B11))
    M5 = matmul_strassen(add_matrix(A11, A12), B22)
    M6 = matmul_strassen(subtract_matrix(A21, A11), add_matrix(B11, B12))
    M7 = matmul_strassen(subtract_matrix(A12, A22), add_matrix(B21, B22))

    # Sonuç blokları
    C11 = add_matrix(subtract_matrix(add_matrix(M1, M4), M5), M7)
    C12 = add_matrix(M3, M5)
    C21 = add_matrix(M2, M4)
    C22 = add_matrix(subtract_matrix(add_matrix(M1, M3), M2), M6)

    # Blokları birleştir
    C = []
    for i in range(len(C11)):
        C.append(C11[i] + C12[i])
    for i in range(len(C21)):
        C.append(C21[i] + C22[i])

    return C
