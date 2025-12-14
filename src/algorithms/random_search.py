import random
import time
from typing import Dict, List
from .base_algorithm import BaseAlgorithm
from ..utils.distance import tour_distance

class RandomSearch(BaseAlgorithm):
    def __init__(self, coords, start_city_index=0, n_iterations=10000):
        super().__init__(coords, start_city_index)
        self.n_iterations = n_iterations
        self.name = "Recherche Aléatoire"
    
    def run(self):
        print(f"\n{'='*60}")
        print(f"{self.name}")
        print(f"{'='*60}")
        print(f"Paramètres:")
        print(f"  - Itérations: {self.n_iterations}")
        print(f"\nExécution...")
        
        start_time = time.time()
        
        self.best_tour = self.generate_initial_solution()
        self.best_distance = tour_distance(self.best_tour, self.coords)
        self.history.append(self.best_distance)
        best_iteration = 0
        
        for iteration in range(1, self.n_iterations):
            current_tour = self.generate_initial_solution()
            current_distance = tour_distance(current_tour, self.coords)
            
            if current_distance < self.best_distance:
                self.best_distance = current_distance
                self.best_tour = current_tour
                best_iteration = iteration
            
            self.history.append(self.best_distance)
            
            if (iteration + 1) % 1000 == 0:
                print(f"  Itération {iteration + 1}/{self.n_iterations} - Meilleure: {self.best_distance:.2f} km")
        
        self.execution_time = time.time() - start_time
        
        print(f"\nRésultats:")
        print(f"  - Meilleure distance: {self.best_distance:.2f} km")
        print(f"  - Temps d'exécution: {self.execution_time:.2f} secondes")
        print(f"  - Itération du meilleur: {best_iteration}")
        print(f"{'='*60}\n")
        
        return self.get_results()