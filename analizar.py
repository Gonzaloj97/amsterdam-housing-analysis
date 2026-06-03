import sqlite3
import pandas as pd
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
conn = sqlite3.connect(os.path.join(base_dir, 'amsterdam_housing.db'))

query = """
SELECT 
    p.Address,
    p.Zip,
    SUBSTR(p.Zip, 1, 4) AS Zone,
    p.Price,
    p.Area,
    ROUND(p.Price / p.Area, 2) AS Precio_m2_propiedad,
    ROUND(avg_zona.Precio_m2_zona, 2) AS Precio_m2_zona,
    ROUND(((p.Price/p.Area) - avg_zona.Precio_m2_zona) 
        / avg_zona.Precio_m2_zona * 100, 1) AS Diferencia_pct
FROM properties_clean p
JOIN (
    SELECT 
        SUBSTR(Zip, 1, 4) AS Zone,
        AVG(Price/Area) AS Precio_m2_zona
    FROM properties_clean
    GROUP BY Zone
) avg_zona ON SUBSTR(p.Zip, 1, 4) = avg_zona.Zone
WHERE (p.Price / p.Area) < avg_zona.Precio_m2_zona
ORDER BY Diferencia_pct ASC
LIMIT 20
"""

df = pd.read_sql_query(query, conn)
conn.close()

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.float_format', '{:,.2f}'.format)

print(df.to_string(index=False))

# Exportar a Excel
output_path = os.path.join(base_dir, 'oportunidades.xlsx')
df.to_excel(output_path, index=False)
print(f"\nExportado a oportunidades.xlsx")