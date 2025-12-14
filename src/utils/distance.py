import numpy as np
from typing import List

def euclidean_distance(city1, city2):
    return np.sqrt(np.sum((city1 - city2) ** 2))

def tour_distance(tour, coords):
    total_distance = 0.0
    n = len(tour)
    for i in range(n):
        city1 = coords[tour[i]]
        city2 = coords[tour[(i + 1) % n]]
        total_distance += euclidean_distance(city1, city2)
    return total_distance