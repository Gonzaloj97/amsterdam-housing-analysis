import sqlite3
import pandas as pd
import os

# Usar la carpeta del script como base
base_dir = os.path.dirname(os.path.abspath(__file__))

# Cargar el CSV
df = pd.read_csv(os.path.join(base_dir, 'amsterdam_housing.csv'))

# Crear la base de datos en la misma carpeta
conn = sqlite3.connect(os.path.join(base_dir, 'amsterdam_housing.db'))

# Cargar los datos en una tabla llamada "properties"
df.to_sql('properties', conn, if_exists='replace', index=False)

conn.close()

print(f"Listo! {len(df)} propiedades cargadas.")