import time
from collections import deque
from typing import Dict, Tuple
from .base_algorithm import BaseAlgorithm
from ..utils.distance import tour_distance
from ..operators.neighborhood import get_all_2opt_neighbors, two_opt

class TabuSearch(BaseAlgorithm):
    def __init__(self, coords, start_city_index=0, tabu_size=20, max_iterations=1000):
        super().__init__(coords, start_city_index)
        self.tabu_size = tabu_size
        self.max_iterations = max_iterations
        self.tabu_list = deque(maxlen=tabu_size)
        self.name = "Recherche Tabou"
    
    def is_tabu(self, move):
        return move in self.tabu_list or (move[1], move[0]) in self.tabu_list
    
    def run(self):
        print(f"\n{'='*60}")
        print(f"{self.name}")
        print(f"{'='*60}")
        print(f"Paramètres:")
        print(f"  - Taille liste tabou: {self.tabu_size}")
        print(f"  - Max itérations: {self.max_iterations}")
        
        start_time = time.time()
        
        current_tour = self.generate_greedy_solution()
        current_distance = tour_distance(current_tour, self.coords)
        
        print(f"\nSolution initiale: {current_distance:.2f} km\n")
        
        self.best_tour = current_tour.copy()
        self.best_distance = current_distance
        self.history.append(self.best_distance)
        
        for iteration in range(1, self.max_iterations + 1):
            best_neighbor = None
            best_neighbor_distance = float('inf')
            best_move = None
            
            n = len(current_tour)
            for i in range(n - 2):
                for j in range(i + 2, n):
                    move = (i, j)
                    
                    if not self.is_tabu(move):
                        neighbor = two_opt(current_tour, i, j)
                        neighbor_distance = tour_distance(neighbor, self.coords)
                        
                        if neighbor_distance < best_neighbor_distance:
                            best_neighbor = neighbor
                            best_neighbor_distance = neighbor_distance
                            best_move = move
                    elif best_neighbor is None:
                        neighbor = two_opt(current_tour, i, j)
                        neighbor_distance = tour_distance(neighbor, self.coords)
                        
                        if neighbor_distance < self.best_distance:
                            best_neighbor = neighbor
                            best_neighbor_distance = neighbor_distance
                            best_move = move
            
            if best_neighbor is not None:
                current_tour = best_neighbor
                current_distance = best_neighbor_distance
                self.tabu_list.append(best_move)
                
                if current_distance < self.best_distance:
                    self.best_tour = current_tour.copy()
                    self.best_distance = current_distance
            
            self.history.append(self.best_distance)
            
            if iteration % 100 == 0:
                print(f"Iter {iteration:4d} | Best: {self.best_distance:.2f} km | Current: {current_distance:.2f} km | Tabou: {len(self.tabu_list)}/{self.tabu_size}")
        
        self.execution_time = time.time() - start_time
        
        print(f"\nRésultats:")
        print(f"  - Distance finale: {self.best_distance:.2f} km")
        print(f"  - Temps: {self.execution_time:.2f} secondes")
        print(f"  - Itérations: {self.max_iterations}")
        print(f"\n✓ Force l'exploration continue !")
        print(f"{'='*60}\n")
        
        return self.get_results()