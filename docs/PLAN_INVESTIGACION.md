# Plan de investigación — alcance de cierre

## Pregunta y objetivo

¿Cómo se relacionan espacialmente las condiciones territoriales con la accesibilidad y la movilidad en Medellín?

Objetivo general: caracterizar e integrar las dimensiones territoriales, de movilidad y de accesibilidad para identificar patrones espaciales, asociaciones y posibles zonas críticas, evaluando la sensibilidad de los resultados a la escala y al soporte territorial.

## Alcance

Medellín, diferenciando las ventanas municipales y urbanas y el contexto metropolitano cuando lo requieran redes, oportunidades y flujos. Manzanas, mallas de 250, 500 y 1.000 m, barrios, comunas y macrozonas EOD son soportes de análisis, no unidades intercambiables. La accesibilidad por red se evalúa en una ventana piloto; la proximidad geométrica no representa acceso efectivo. No desagregar demanda de viajes sin hipótesis y validación explícitas.

## Cadena analítica

| Bloque | Notebooks | Propósito |
|---|---|---|
| Insumos y territorio | 00, 01 | Trazabilidad y caracterización de población, topografía y condiciones territoriales. |
| Oportunidades y oferta | 02, 02B, 02C | Patrones de puntos, oferta registrada de transporte y modelos estadísticos. |
| Estructura espacial | 03, 03B, 03C | Autocorrelación, cartografía, tipologías, regionalización y sensibilidad. |
| Accesibilidad y movilidad | 04, 05 | Proximidad, redes piloto, estructura de viajes EOD 2025. |
| Integración multiescalar | 06, 06B | Asociaciones, comparación de soportes y MAUP. |
| Métodos complementarios | 07, 08, 09 | Heterogeneidad espacial, modelos avanzados y geoestadística; interpretar según diagnósticos. |
| Extensión satelital | 10 | Flujo GEE preparado pero no ejecutado con éxito; excluido de los hallazgos. |
| Síntesis y comunicación | 11 | Bases espaciales, consultas, visor y síntesis territorial y por manzanas. |

La secuencia completa y los enlaces de los 17 notebooks están en el [README principal](../README.md). Referencia docente: repositorio [Análisis Geoespacial](https://github.com/edieraristizabal/AnalisisGeoespacial), por citar formalmente según los cuadernos utilizados.

## Criterios para el manuscrito

Priorizar los métodos que respondan la pregunta central y tengan resultados y diagnósticos interpretables. No presentar toda la colección de modelos como evidencia equivalente. Distinguir patrones descriptivos, contrastes frente a referencias y asociaciones estadísticas; no establecer causalidad. Documentar datos omitidos, diferencias de soporte, supuestos, umbrales y límites de cobertura. No reportar MGWR, forma alfa, productos GEE ni ejecución PostGIS como resultados obtenidos.

## Cierre académico

- Consolidar documentación y dependencias del entorno.
- Seleccionar figuras y tablas definitivas a partir del inventario y los controles del notebook 11 y de los notebooks de origen.
- Elaborar manuscrito en LaTeX: introducción, datos y metodología, resultados, discusión, conclusiones y referencias.
- Preparar presentación y revisión cruzada con los resultados publicados.

No se prevén nuevos modelos para el cierre del curso salvo corrección de problemas que comprometan los hallazgos. Las extensiones metodológicas se reservan para trabajos posteriores y la investigación de corredores urbanos.
