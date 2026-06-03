SELECT 
    p.Address,
    p.Zip,
    SUBSTR(p.Zip, 1, 4) AS Zone,
    p.Price,
    p.Area,
    ROUND(p.Price / p.Area, 2) AS Precio_m2_propiedad,
    ROUND(avg_zona.PrecAio_m2_zona, 2) AS Precio_m2_zona,
    ROUND(((p.Price/p.Area) - avg_zona.Precio_m2_zona) / avg_zona.Precio_m2_zona * 100, 1) AS Diferencia_pct
FROM properties_clean p
JOIN (SELECT 
    SUBSTR(Zip, 1, 4) AS Zone,
    AVG(Price/Area) AS Precio_m2_zona
FROM properties_clean
GROUP BY Zone
) avg_zona ON SUBSTR(p.Zip, 1, 4) = avg_zona.Zone
WHERE (p.Price / p.Area) < avg_zona.Precio_m2_zona
ORDER BY Diferencia_pct ASC
LIMIT 20;