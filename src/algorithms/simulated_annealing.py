import time
import math
import random
from typing import Dict
from .base_algorithm import BaseAlgorithm
from ..utils.distance import tour_distance
from ..operators.neighborhood import get_random_neighbor_2opt

class SimulatedAnnealing(BaseAlgorithm):
    def __init__(self, coords, start_city_index=0, T0=1000, alpha=0.995, T_min=0.01):
        super().__init__(coords, start_city_index)
        self.T0 = T0
        self.alpha = alpha
        self.T_min = T_min
        self.name = "Recuit Simulé"
    
    def run(self):
        print(f"\n{'='*60}")
        print(f"{self.name}")
        print(f"{'='*60}")
        print(f"Paramètres:")
        print(f"  - Température initiale (T0): {self.T0}")
        print(f"  - Alpha (refroidissement): {self.alpha}")
        print(f"  - Température minimale: {self.T_min}")
        
        start_time = time.time()
        
        current_tour = self.generate_greedy_solution()
        current_distance = tour_distance(current_tour, self.coords)
        
        print(f"\nSolution initiale: {current_distance:.2f} km")
        
        self.best_tour = current_tour.copy()
        self.best_distance = current_distance
        self.history.append(self.best_distance)
        
        T = self.T0
        iteration = 0
        accepted_worse = 0
        
        print(f"Température: {T:.2f}\n")
        
        while T > self.T_min:
            iteration += 1
            
            neighbor_tour = get_random_neighbor_2opt(current_tour)
            neighbor_distance = tour_distance(neighbor_tour, self.coords)
            
            delta_E = neighbor_distance - current_distance
            
            if delta_E < 0:
                current_tour = neighbor_tour
                current_distance = neighbor_distance
                
                if current_distance < self.best_distance:
                    self.best_tour = current_tour.copy()
                    self.best_distance = current_distance
            else:
                probability = math.exp(-delta_E / T)
                if random.random() < probability:
                    current_tour = neighbor_tour
                    current_distance = neighbor_distance
                    accepted_worse += 1
            
            self.history.append(self.best_distance)
            T *= self.alpha
            
            if iteration % 500 == 0:
                print(f"T={T:7.2f} | Best: {self.best_distance:.2f} km | Current: {current_distance:.2f} km")
        
        self.execution_time = time.time() - start_time
        
        print(f"\nRésultats:")
        print(f"  - Distance finale: {self.best_distance:.2f} km")
        print(f"  - Temps: {self.execution_time:.2f} secondes")
        print(f"  - Itérations: {iteration}")
        print(f"  - Solutions acceptées (détériorations): {accepted_worse}")
        print(f"\n✓ Échappé de l'optimum local !")
        print(f"{'='*60}\n")
        
        return self.get_results()