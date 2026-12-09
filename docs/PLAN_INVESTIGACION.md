# Plan de investigación

## Pregunta y objetivo

¿Cómo se relacionan espacialmente las condiciones territoriales con la accesibilidad y la movilidad en Medellín?

Objetivo general: caracterizar e integrar las dimensiones territoriales, de movilidad y de accesibilidad para identificar patrones, asociaciones y posibles zonas críticas.

## Alcance provisional

Medellín urbano como punto de partida; considerar el contexto metropolitano cuando sea necesario para no truncar redes, oportunidades y viajes en los límites municipales. Barrios como unidades candidatas, sujetos a compatibilidad con manzanas censales y macrozonas EOD. No desagregar demanda sin hipótesis y validación explícitas.

## Cadena de análisis

| Notebook | Alcance previsto |
|---|---|
| 00_Adquisicion_datos | Inventario, formatos, CRS, cobertura, fuentes y calidad |
| 01_Caracterizacion_territorial | Elevación, pendientes, población, estratos |
| 02_Analisis_puntos | Equipamientos, estaciones, oportunidades; patrones y proximidad |
| 03_Analisis_areas | Indicadores por unidad territorial, coropletas y autocorrelación espacial |
| 04_Accesibilidad_redes | Conectividad, distancias, tiempos e isócronas según datos y supuestos |
| 05_Analisis_movilidad | Generación y atracción de viajes EOD 2025 a la escala compatible |
| 06_Integracion_territorial | Asociaciones, tipologías y zonas críticas; sensibilidad |

Métodos candidatos: análisis de puntos, Voronoi, DBSCAN, Moran global, LISA y agrupamiento multivariado. Su aplicación dependerá de las hipótesis, distribución y soporte de los datos; no se usarán mecánicamente. Referencia docente: repositorio [Análisis Geoespacial](https://github.com/edieraristizabal/AnalisisGeoespacial), pendiente de citar formalmente según cuadernos utilizados.

Productos previstos: notebooks reproducibles, mapas, tablas, presentación final y manuscrito. Ningún resultado inferencial se considera obtenido todavía.
