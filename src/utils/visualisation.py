import matplotlib.pyplot as plt
import numpy as np
import os

class Visualizer:
    def __init__(self, save_dir="results/plots"):
        self.save_dir = save_dir
        os.makedirs(save_dir, exist_ok=True)
    
    def plot_tour(self, tour, coords, cities, distance, title, filename=None):
        plt.figure(figsize=(14, 10))
        plt.scatter(coords[:, 0], coords[:, 1], c='red', s=200, zorder=3)
        
        for i in range(len(tour)):
            start = coords[tour[i]]
            end = coords[tour[(i + 1) % len(tour)]]
            plt.plot([start[0], end[0]], [start[1], end[1]], 'b-', linewidth=2, alpha=0.7)
        
        start_city = coords[tour[0]]
        plt.scatter(start_city[0], start_city[1], c='green', s=400, marker='*', zorder=4, label='Départ (Alger)')
        
        for i, city in enumerate(cities):
            plt.annotate(city, (coords[i, 0], coords[i, 1]), xytext=(5, 5), textcoords='offset points', fontsize=9)
        
        plt.xlabel('X (km)', fontsize=12)
        plt.ylabel('Y (km)', fontsize=12)
        plt.title(f'{title}\nDistance totale: {distance:.2f} km', fontsize=14)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if filename:
            filepath = os.path.join(self.save_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"Carte sauvegardée: {filepath}")
        plt.close()
    
    def plot_evolution(self, history, title, xlabel="Itérations", filename=None):
        plt.figure(figsize=(12, 6))
        plt.plot(history, linewidth=2, color='blue')
        plt.xlabel(xlabel, fontsize=12)
        plt.ylabel('Distance (km)', fontsize=12)
        plt.title(f'{title}\nÉvolution de la meilleure solution', fontsize=14)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if filename:
            filepath = os.path.join(self.save_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"Graphique sauvegardé: {filepath}")
        plt.close()
    
    def plot_comparison(self, results, filename=None):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        
        algorithms = list(results.keys())
        distances = [results[alg]['best_distance'] for alg in algorithms]
        times = [results[alg]['execution_time'] for alg in algorithms]
        
        bars1 = ax1.bar(algorithms, distances, color='steelblue')
        ax1.set_ylabel('Distance (km)', fontsize=12)
        ax1.set_title('Comparaison des distances', fontsize=14)
        ax1.tick_params(axis='x', rotation=45)
        
        for bar in bars1:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height, f'{height:.0f}', ha='center', va='bottom')
        
        bars2 = ax2.bar(algorithms, times, color='coral')
        ax2.set_ylabel('Temps (secondes)', fontsize=12)
        ax2.set_title("Comparaison des temps d'exécution", fontsize=14)
        ax2.tick_params(axis='x', rotation=45)
        
        for bar in bars2:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height, f'{height:.1f}s', ha='center', va='bottom')
        
        plt.tight_layout()
        
        if filename:
            filepath = os.path.join(self.save_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            print(f"Comparaison sauvegardée: {filepath}")
        plt.close()