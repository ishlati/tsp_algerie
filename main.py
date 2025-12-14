import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.utils.data_loader import DataLoader
from src.utils.visualisation import Visualizer
from src.algorithms.random_search import RandomSearch
from src.algorithms.local_search import LocalSearch
from src.algorithms.hill_climbing import HillClimbing
from src.algorithms.simulated_annealing import SimulatedAnnealing
from src.algorithms.tabu_search import TabuSearch
from src.algorithms.genetic_algorithm import GeneticAlgorithm
import json


def print_tour_details(tour, cities, distance, algorithm_name):
    """Affiche le détail du parcours"""
    print(f"\n{'='*80}")
    print(f"PARCOURS DÉTAILLÉ - {algorithm_name}")
    print(f"{'='*80}")
    print(f"Distance totale: {distance:.2f} km")
    print(f"\nTrajet:")
    tour_cities = [cities[idx] for idx in tour]
    print(" → ".join(tour_cities) + f" → {cities[tour[0]]}")
    print("="*80)


def main():
    """Fonction principale"""
    
    print("\n" + "="*70)
    print(" "*15 + "PROJET TSP - 20 VILLES D'ALGÉRIE")
    print("="*70)
    
    # 1. Charger les données
    print("\n1. Chargement des données...")
    loader = DataLoader('data/algeria_20_cities_xy.csv')
    loader.load_data()
    
    cities = loader.get_cities()
    coords = loader.get_coordinates()
    
    print(f"   Nombre de villes: {len(cities)}")
    print(f"   Ville de départ: {cities[0]}")
    
    # 2. Créer le visualiseur
    viz = Visualizer()
    
    # 3. Dictionnaire pour stocker tous les résultats
    all_results = {}
    
    # 4. Exécuter tous les algorithmes
    print("\n2. Exécution des algorithmes...")
    
    # ========== RECHERCHE ALÉATOIRE ==========
    algo_random = RandomSearch(coords, n_iterations=10000)
    result_random = algo_random.run()
    all_results['Aléatoire'] = result_random
    
    # Afficher le trajet
    print_tour_details(result_random['best_tour'], cities, 
                      result_random['best_distance'], "Recherche Aléatoire")
    
    # Visualiser
    viz.plot_tour(result_random['best_tour'], coords, cities, 
                  result_random['best_distance'], 
                  "Recherche Aléatoire", "random_search_tour.png")
    viz.plot_evolution(result_random['history'], "Recherche Aléatoire",
                      filename="random_search_evolution.png")
    
    # ========== RECHERCHE LOCALE ==========
    algo_local = LocalSearch(coords, max_iterations=1000)
    result_local = algo_local.run()
    all_results['Locale'] = result_local
    
    # Afficher le trajet
    print_tour_details(result_local['best_tour'], cities,
                      result_local['best_distance'], "Recherche Locale")
    
    viz.plot_tour(result_local['best_tour'], coords, cities,
                  result_local['best_distance'],
                  "Recherche Locale", "local_search_tour.png")
    viz.plot_evolution(result_local['history'], "Recherche Locale",
                      filename="local_search_evolution.png")
    
    # ========== HILL CLIMBING ==========
    algo_hill = HillClimbing(coords, max_iterations=1000)
    result_hill = algo_hill.run()
    all_results['Hill Climbing'] = result_hill
    
    # Afficher le trajet
    print_tour_details(result_hill['best_tour'], cities,
                      result_hill['best_distance'], "Hill Climbing")
    
    viz.plot_tour(result_hill['best_tour'], coords, cities,
                  result_hill['best_distance'],
                  "Hill Climbing", "hill_climbing_tour.png")
    viz.plot_evolution(result_hill['history'], "Hill Climbing",
                      filename="hill_climbing_evolution.png")
    
    # ========== RECUIT SIMULÉ ==========
    algo_sa = SimulatedAnnealing(coords, T0=1000, alpha=0.995, T_min=0.01)
    result_sa = algo_sa.run()
    all_results['Recuit Simulé'] = result_sa
    
    # Afficher le trajet
    print_tour_details(result_sa['best_tour'], cities,
                      result_sa['best_distance'], "Recuit Simulé")
    
    viz.plot_tour(result_sa['best_tour'], coords, cities,
                  result_sa['best_distance'],
                  "Recuit Simulé", "simulated_annealing_tour.png")
    viz.plot_evolution(result_sa['history'], "Recuit Simulé",
                      filename="simulated_annealing_evolution.png")
    
    # ========== RECHERCHE TABOU ==========
    algo_tabu = TabuSearch(coords, tabu_size=20, max_iterations=1000)
    result_tabu = algo_tabu.run()
    all_results['Tabou'] = result_tabu
    
    # Afficher le trajet
    print_tour_details(result_tabu['best_tour'], cities,
                      result_tabu['best_distance'], "Recherche Tabou")
    
    viz.plot_tour(result_tabu['best_tour'], coords, cities,
                  result_tabu['best_distance'],
                  "Recherche Tabou", "tabu_search_tour.png")
    viz.plot_evolution(result_tabu['history'], "Recherche Tabou",
                      filename="tabu_search_evolution.png")
    
    # ========== ALGORITHME GÉNÉTIQUE ==========
    algo_genetic = GeneticAlgorithm(coords, population_size=100, 
                                    n_generations=500,
                                    crossover_rate=0.8,
                                    mutation_rate=0.05)
    result_genetic = algo_genetic.run()
    all_results['Génétique'] = result_genetic
    
    # Afficher le trajet
    print_tour_details(result_genetic['best_tour'], cities,
                      result_genetic['best_distance'], "Algorithme Génétique")
    
    viz.plot_tour(result_genetic['best_tour'], coords, cities,
                  result_genetic['best_distance'],
                  "Algorithme Génétique", "genetic_algorithm_tour.png")
    viz.plot_evolution(result_genetic['history'], "Algorithme Génétique",
                      xlabel="Générations",
                      filename="genetic_algorithm_evolution.png")
    
    # 5. Comparaison globale
    print("\n3. Génération de la comparaison globale...")
    viz.plot_comparison(all_results, filename="comparison.png")
    
    # 6. Tableau récapitulatif
    print("\n" + "="*70)
    print(" "*20 + "TABLEAU RÉCAPITULATIF")
    print("="*70)
    print(f"{'Algorithme':<20} | {'Distance (km)':<15} | {'Temps (s)':<12} | {'Itérations':<12}")
    print("-"*70)
    
    for name, result in all_results.items():
        iterations = len(result['history'])
        print(f"{name:<20} | {result['best_distance']:<15.2f} | "
              f"{result['execution_time']:<12.2f} | {iterations:<12}")
    
    print("="*70)
    
    # Meilleur algorithme
    best_algo = min(all_results.items(), key=lambda x: x[1]['best_distance'])
    fastest_algo = min(all_results.items(), key=lambda x: x[1]['execution_time'])
    
    print(f"\n✓ Meilleure solution : {best_algo[0]} ({best_algo[1]['best_distance']:.2f} km)")
    print(f"✓ Plus rapide        : {fastest_algo[0]} ({fastest_algo[1]['execution_time']:.2f} s)")
    
    # 7. Sauvegarder les résultats en JSON
    print("\n4. Sauvegarde des résultats...")
    
    # Créer le dossier stats s'il n'existe pas
    os.makedirs('results/stats', exist_ok=True)
    
    # Préparer les données pour JSON avec noms de villes
    results_json = {}
    for name, result in all_results.items():
        # Convertir les indices en noms de villes
        tour_with_names = [cities[idx] for idx in result['best_tour']]
        
        results_json[name] = {
            'best_distance': float(result['best_distance']),
            'execution_time': float(result['execution_time']),
            'best_tour_indices': [int(x) for x in result['best_tour']],
            'best_tour_cities': tour_with_names,
            'history_length': len(result['history'])
        }
    
    with open('results/stats/all_results.json', 'w', encoding='utf-8') as f:
        json.dump(results_json, f, indent=2, ensure_ascii=False)
    
    print("   ✓ Résultats sauvegardés dans results/stats/all_results.json")
    print("   ✓ Graphiques sauvegardés dans results/plots/")
    
    print("\n" + "="*70)
    print(" "*25 + "TERMINÉ !")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()