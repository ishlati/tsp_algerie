from abc import ABC, abstractmethod
import numpy as np
import random
from typing import List, Dict
import time

class BaseAlgorithm(ABC):
    def __init__(self, coords, start_city_index=0):
        self.coords = coords
        self.n_cities = len(coords)
        self.start_city_index = start_city_index
        self.best_tour = None
        self.best_distance = float('inf')
        self.history = []
        self.execution_time = 0
        self.name = self.__class__.__name__
    
    def generate_initial_solution(self):
        cities = list(range(self.n_cities))
        cities.remove(self.start_city_index)
        random.shuffle(cities)
        return [self.start_city_index] + cities
    
    def generate_greedy_solution(self):
        unvisited = set(range(self.n_cities))
        tour = [self.start_city_index]
        unvisited.remove(self.start_city_index)
        current_city = self.start_city_index
        
        while unvisited:
            nearest_city = min(unvisited, key=lambda city: np.linalg.norm(self.coords[current_city] - self.coords[city]))
            tour.append(nearest_city)
            unvisited.remove(nearest_city)
            current_city = nearest_city
        return tour
    
    @abstractmethod
    def run(self):
        pass
    
    def get_results(self):
        return {
            'algorithm': self.name,
            'best_tour': self.best_tour,
            'best_distance': self.best_distance,
            'execution_time': self.execution_time,
            'history': self.history
        }