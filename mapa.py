import sqlite3
import pandas as pd
import folium
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
conn = sqlite3.connect(os.path.join(base_dir, 'amsterdam_housing.db'))

query = """
SELECT 
    p.Address,
    p.Price,
    p.Area,
    p.Lat,
    p.Lon,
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
AND p.Lat BETWEEN 52.28 AND 52.43
AND p.Lon BETWEEN 4.72 AND 5.08
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Crear mapa centrado en Amsterdam
mapa = folium.Map(location=[52.3676, 4.9041], zoom_start=12)

# Agregar un punto por cada oportunidad
for _, row in df.iterrows():
    folium.CircleMarker(
        location=[row['Lat'], row['Lon']],
        radius=8,
        color='#1a3a5c',
        fill=True,
        fill_color='#4a90d9',
        fill_opacity=0.7,
        popup=folium.Popup(
            f"<b>{row['Address']}</b><br>"
            f"Precio: €{row['Price']:,.0f}<br>"
            f"Área: {row['Area']} m²<br>"
            f"€/m²: {row['Precio_m2_propiedad']:,.0f}<br>"
            f"Promedio zona: {row['Precio_m2_zona']:,.0f}<br>"
            f"Descuento: {row['Diferencia_pct']}%",
            max_width=200
        )
    ).add_to(mapa)

# Guardar como HTML
output_path = os.path.join(base_dir, 'mapa_oportunidades.html')
mapa.save(output_path)
print("Mapa guardado como mapa_oportunidades.html")