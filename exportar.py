import sqlite3
import pandas as pd
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
conn = sqlite3.connect(os.path.join(base_dir, 'amsterdam_housing.db'))

# Query de análisis por zona
query = """
SELECT 
    SUBSTR(Zip, 1, 4) AS Zone,
    COUNT(*) AS Cantidad,
    ROUND(AVG(Price/Area), 2) AS Precio_m2,
    ROUND(AVG(Price), 2) AS Precio_Promedio,
    MIN(Price) AS Precio_min,
    MAX(Price) AS Precio_max
FROM properties_clean
GROUP BY Zone
HAVING COUNT(*) > 5
ORDER BY Precio_m2 DESC
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Exportar a Excel
output_path = os.path.join(base_dir, 'analisis_zonas.xlsx')
df.to_excel(output_path, index=False)

print(f"Listo! {len(df)} zonas exportadas a analisis_zonas.xlsx")