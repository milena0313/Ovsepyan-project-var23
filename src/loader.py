# -*- coding: utf-8 -*-
"""
Скрипт загрузки данных для проекта CDAP
Вариант 23 - Здравоохранение
"""

import pandas as pd

class DataLoader:
    """Класс для загрузки данных о вакцинации"""
    
    def init(self):
        self.data_source = "https://ourworldindata.org/covid-vaccinations"
        self.local_path = "../data/raw/country_vaccinations.csv"
    
    def load_data(self):
        print(f"Loading data from: {self.local_path}")
        print(f"Data source: {self.data_source}")
        
        df = pd.read_csv(self.local_path)
        print(f"Total records: {len(df)}")
        
        return df


if name == "main":
    loader = DataLoader()
    df = loader.load_data()
    print("Data loading completed")
