# -*- coding: utf-8 -*-
"""
Скрипт загрузки данных для проекта CDAP
Вариант 23 - Здравоохранение
"""

import pandas as pd

class DataLoader:
    """Класс для загрузки данных о вакцинации"""
    
    def init(self):
        # URL источника данных
        self.data_source = "https://www.kaggle.com/datasets/gpreda/covid-world-vaccination-progress"
        self.local_path = "../data/raw/country_vaccinations.csv"
    
    def load_data(self):
        """Загрузка данных из локального CSV файла"""
        print(f"Loading data from: {self.local_path}")
        print(f"Data source: {self.data_source}")
        
        df = pd.read_csv(self.local_path)
        
        print(f"Total records: {len(df)}")
        print(f"Columns: {df.columns.tolist()}")
        
        return df
    
    def filter_by_country(self, df, country='United Kingdom'):
        """Фильтрация данных по стране"""
        df_filtered = df[df['country'] == country].copy()
        print(f"Filtered by country: {country} ({len(df_filtered)} records)")
        return df_filtered


if name == "main":
    loader = DataLoader()
    df = loader.load_data()
    df = loader.filter_by_country(df)
    print("Data loading completed successfully")
