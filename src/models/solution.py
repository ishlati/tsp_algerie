import numpy as np
from typing import List

def tour_distance_local(tour, coords):
    total = 0.0
    n = len(tour)
    for i in range(n):
        city1 = coords[tour[i]]
        city2 = coords[tour[(i + 1) % n]]
        total += np.sqrt(np.sum((city1 - city2) ** 2))
    return total

class Solution:
    def __init__(self, tour, coords):
        self.tour = tour
        self.coords = coords
        self.distance = tour_distance_local(tour, coords)
    
    def copy(self):
        return Solution(self.tour.copy(), self.coords)
    
    def is_valid(self):
        return len(set(self.tour)) == len(self.tour)
    
    def recalculate_distance(self):
        self.distance = tour_distance_local(self.tour, self.coords)
    
    def __lt__(self, other):
        return self.distance < other.distance
    
    def __repr__(self):
        return f"Solution(distance={self.distance:.2f} km)"