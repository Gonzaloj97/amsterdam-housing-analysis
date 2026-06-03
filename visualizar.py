import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
conn = sqlite3.connect(os.path.join(base_dir, 'amsterdam_housing.db'))

query = """
SELECT 
    SUBSTR(Zip, 1, 4) AS Zone,
    ROUND(AVG(Price/Area), 2) AS Precio_m2,
    ROUND(AVG(Price), 2) AS Precio_Promedio
FROM properties_clean
GROUP BY Zone
HAVING COUNT(*) > 5
ORDER BY Precio_m2 DESC
LIMIT 15
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Dos gráficos lado a lado
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Gráfico 1 — Precio por m²
ax1.bar(df['Zone'], df['Precio_m2'], color='#1a3a5c')
ax1.set_title('Precio por m² — Top 15 Zonas', fontsize=12)
ax1.set_ylabel('€ por m²')
ax1.set_xticklabels(df['Zone'], rotation=45)

# Gráfico 2 — Precio Promedio
ax2.bar(df['Zone'], df['Precio_Promedio'], color='#4a90d9')
ax2.set_title('Precio Promedio — Top 15 Zonas', fontsize=12)
ax2.set_ylabel('€')
ax2.set_xticklabels(df['Zone'], rotation=45)

plt.tight_layout()
plt.savefig(os.path.join(base_dir, 'grafico_zonas.png'), dpi=150)
plt.show()

print("Gráfico guardado.")