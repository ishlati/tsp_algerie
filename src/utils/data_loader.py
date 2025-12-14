import pandas as pd
import numpy as np
from typing import List

class DataLoader:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.df = None
        
    def load_data(self):
        self.df = pd.read_csv(self.filepath)
        print(f"Données chargées: {len(self.df)} villes")
    
    def get_cities(self):
        if self.df is None:
            self.load_data()
        return self.df['city'].tolist()
    
    def get_coordinates(self):
        if self.df is None:
            self.load_data()
        return self.df[['x_km', 'y_km']].values