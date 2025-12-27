import random

def generate_random_array(n):
    return [random.randint(0, 10**6) for _ in range(n)]

def generate_sorted_array(n):
    return sorted(generate_random_array(n))

def generate_reversed_array(n):
    return list(reversed(generate_sorted_array(n)))

def generate_random_matrix(n):
    return [[random.randint(0, 10) for _ in range(n)] for _ in range(n)]
