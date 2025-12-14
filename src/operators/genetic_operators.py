import numpy as np
import random
from typing import List, Tuple

def tournament_selection(population, fitness_scores, tournament_size=5):
    tournament_indices = random.sample(range(len(population)), tournament_size)
    tournament_fitness = [fitness_scores[i] for i in tournament_indices]
    winner_index = tournament_indices[np.argmax(tournament_fitness)]
    return population[winner_index].copy()

def roulette_wheel_selection(population, fitness_scores):
    total_fitness = sum(fitness_scores)
    probabilities = [f / total_fitness for f in fitness_scores]
    selected_index = np.random.choice(len(population), p=probabilities)
    return population[selected_index].copy()

def order_crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    
    child1 = [None] * size
    child2 = [None] * size
    
    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]
    
    def fill_child(child, parent):
        parent_idx = end
        child_idx = end
        while None in child:
            if parent[parent_idx % size] not in child:
                child[child_idx % size] = parent[parent_idx % size]
                child_idx += 1
            parent_idx += 1
        return child
    
    child1 = fill_child(child1, parent2)
    child2 = fill_child(child2, parent1)
    
    return child1, child2

def pmx_crossover(parent1, parent2):
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    
    child1 = [-1] * size
    child2 = [-1] * size
    
    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]
    
    def create_mapping(segment1, segment2):
        mapping = {}
        for i in range(len(segment1)):
            mapping[segment2[i]] = segment1[i]
        return mapping
    
    mapping1 = create_mapping(parent1[start:end], parent2[start:end])
    mapping2 = create_mapping(parent2[start:end], parent1[start:end])
    
    def fill_pmx(child, parent, mapping):
        for i in range(size):
            if child[i] == -1:
                candidate = parent[i]
                while candidate in child:
                    candidate = mapping.get(candidate, candidate)
                child[i] = candidate
        return child
    
    child1 = fill_pmx(child1, parent2, mapping1)
    child2 = fill_pmx(child2, parent1, mapping2)
    
    return child1, child2

def swap_mutation(individual):
    mutated = individual.copy()
    i, j = random.sample(range(len(mutated)), 2)
    mutated[i], mutated[j] = mutated[j], mutated[i]
    return mutated

def inversion_mutation(individual):
    mutated = individual.copy()
    i, j = sorted(random.sample(range(len(mutated)), 2))
    mutated[i:j+1] = reversed(mutated[i:j+1])
    return mutated

def scramble_mutation(individual):
    mutated = individual.copy()
    i, j = sorted(random.sample(range(len(mutated)), 2))
    segment = mutated[i:j+1]
    random.shuffle(segment)
    mutated[i:j+1] = segment
    return mutated