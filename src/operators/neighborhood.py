import random
from typing import List

def two_opt(tour, i, j):
    new_tour = tour[:i+1] + tour[i+1:j+1][::-1] + tour[j+1:]
    return new_tour

def swap(tour, i, j):
    new_tour = tour.copy()
    new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
    return new_tour

def get_all_2opt_neighbors(tour):
    neighbors = []
    n = len(tour)
    for i in range(n - 2):
        for j in range(i + 2, n):
            if j - i == n - 1:
                continue
            neighbor = two_opt(tour, i, j)
            neighbors.append(neighbor)
    return neighbors

def get_all_swap_neighbors(tour):
    neighbors = []
    n = len(tour)
    for i in range(n):
        for j in range(i + 1, n):
            neighbor = swap(tour, i, j)
            neighbors.append(neighbor)
    return neighbors

def get_random_neighbor_2opt(tour):
    n = len(tour)
    i = random.randint(0, n - 3)
    j = random.randint(i + 2, n - 1)
    return two_opt(tour, i, j)

def get_random_neighbor_swap(tour):
    n = len(tour)
    i, j = random.sample(range(n), 2)
    return swap(tour, i, j)