import time
import random
from typing import Dict, List
from .base_algorithm import BaseAlgorithm
from ..utils.distance import tour_distance
from ..operators.genetic_operators import tournament_selection, order_crossover, swap_mutation

class GeneticAlgorithm(BaseAlgorithm):
    def __init__(self, coords, start_city_index=0, population_size=100, n_generations=500, crossover_rate=0.8, mutation_rate=0.05, tournament_size=5):
        super().__init__(coords, start_city_index)
        self.population_size = population_size
        self.n_generations = n_generations
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.tournament_size = tournament_size
        self.name = "Algorithme Génétique"
    
    def initialize_population(self):
        population = []
        for _ in range(self.population_size):
            individual = self.generate_initial_solution()
            population.append(individual)
        return population
    
    def evaluate_population(self, population):
        fitness_scores = []
        for individual in population:
            distance = tour_distance(individual, self.coords)
            fitness = 1.0 / (1.0 + distance)
            fitness_scores.append(fitness)
        return fitness_scores
    
    def run(self):
        print(f"\n{'='*60}")
        print(f"{self.name}")
        print(f"{'='*60}")
        print(f"Paramètres:")
        print(f"  - Taille population: {self.population_size}")
        print(f"  - Générations: {self.n_generations}")
        print(f"  - Taux de croisement: {self.crossover_rate}")
        print(f"  - Taux de mutation: {self.mutation_rate}")
        print(f"  - Sélection: Tournoi (k={self.tournament_size})")
        
        start_time = time.time()
        
        print(f"\nInitialisation de la population... ", end="")
        population = self.initialize_population()
        print("✓")
        
        total_crossovers = 0
        total_mutations = 0
        
        for generation in range(1, self.n_generations + 1):
            fitness_scores = self.evaluate_population(population)
            
            best_idx = fitness_scores.index(max(fitness_scores))
            best_individual = population[best_idx]
            best_distance = tour_distance(best_individual, self.coords)
            
            if best_distance < self.best_distance:
                self.best_distance = best_distance
                self.best_tour = best_individual.copy()
            
            self.history.append(self.best_distance)
            
            avg_distance = sum(tour_distance(ind, self.coords) for ind in population) / len(population)
            
            if generation == 1 or generation % 50 == 0 or generation == self.n_generations:
                print(f"Génération {generation:4d} | Best: {self.best_distance:.2f} km | Avg: {avg_distance:.2f} km")
            
            new_population = []
            
            while len(new_population) < self.population_size:
                parent1 = tournament_selection(population, fitness_scores, self.tournament_size)
                parent2 = tournament_selection(population, fitness_scores, self.tournament_size)
                
                if random.random() < self.crossover_rate:
                    child1, child2 = order_crossover(parent1, parent2)
                    total_crossovers += 1
                else:
                    child1, child2 = parent1.copy(), parent2.copy()
                
                if random.random() < self.mutation_rate:
                    child1 = swap_mutation(child1)
                    total_mutations += 1
                
                if random.random() < self.mutation_rate:
                    child2 = swap_mutation(child2)
                    total_mutations += 1
                
                new_population.append(child1)
                if len(new_population) < self.population_size:
                    new_population.append(child2)
            
            population = new_population
        
        self.execution_time = time.time() - start_time
        
        print(f"\nRésultats:")
        print(f"  - Distance finale: {self.best_distance:.2f} km (meilleur individu)")
        print(f"  - Distance moyenne finale: {avg_distance:.2f} km")
        print(f"  - Temps: {self.execution_time:.2f} secondes")
        print(f"  - Générations: {self.n_generations}")
        print(f"  - Croisements effectués: {total_crossovers}")
        print(f"  - Mutations effectuées: {total_mutations}")
        print(f"\n✓ Meilleure solution trouvée !")
        print(f"{'='*60}\n")
        
        return self.get_results()