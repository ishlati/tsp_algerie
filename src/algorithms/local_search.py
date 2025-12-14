import time
from typing import Dict
from .base_algorithm import BaseAlgorithm
from ..utils.distance import tour_distance
from ..operators.neighborhood import get_all_2opt_neighbors

class LocalSearch(BaseAlgorithm):
    def __init__(self, coords, start_city_index=0, max_iterations=1000):
        super().__init__(coords, start_city_index)
        self.max_iterations = max_iterations
        self.name = "Recherche Locale (2-opt)"
    
    def run(self):
        print(f"\n{'='*60}")
        print(f"{self.name}")
        print(f"{'='*60}")
        print(f"Paramètres:")
        print(f"  - Max itérations: {self.max_iterations}")
        
        start_time = time.time()
        
        current_tour = self.generate_greedy_solution()
        current_distance = tour_distance(current_tour, self.coords)
        
        print(f"\nSolution initiale: {current_distance:.2f} km")
        
        self.best_tour = current_tour
        self.best_distance = current_distance
        self.history.append(self.best_distance)
        
        iteration = 0
        improved = True
        
        while improved and iteration < self.max_iterations:
            improved = False
            iteration += 1
            
            neighbors = get_all_2opt_neighbors(current_tour)
            best_neighbor = None
            best_neighbor_distance = current_distance
            
            for neighbor in neighbors:
                neighbor_distance = tour_distance(neighbor, self.coords)
                if neighbor_distance < best_neighbor_distance:
                    best_neighbor = neighbor
                    best_neighbor_distance = neighbor_distance
                    improved = True
            
            if improved:
                current_tour = best_neighbor
                current_distance = best_neighbor_distance
                
                if current_distance < self.best_distance:
                    self.best_tour = current_tour
                    self.best_distance = current_distance
                
                self.history.append(self.best_distance)
                
                if iteration % 10 == 0:
                    print(f"Itération {iteration}: {self.best_distance:.2f} km")
        
        self.execution_time = time.time() - start_time
        
        improvement = current_distance - self.history[0]
        improvement_pct = (improvement / self.history[0]) * 100
        
        print(f"\nRésultats:")
        print(f"  - Distance finale: {self.best_distance:.2f} km")
        print(f"  - Amélioration: {abs(improvement):.2f} km ({abs(improvement_pct):.1f}%)")
        print(f"  - Temps: {self.execution_time:.2f} secondes")
        print(f"  - Itérations: {iteration}")
        if not improved:
            print(f"  - Optimum local atteint")
        print(f"{'='*60}\n")
        
        return self.get_results()