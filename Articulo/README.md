# Artículo científico — entrega final

## [Descargar artículo completo (PDF)](https://github.com/sahenaom/AnalisisGeoespacial_UNAL_2026/raw/refs/heads/main/Distribucion_espacial_de_la_siniestralidad_vial_en_Medellin_2025.pdf)

**Distribución espacial y factores territoriales asociados a la siniestralidad vial en Medellín, 2025: un análisis geoespacial multiescalar.**

Santiago Henao Mejía · Universidad Nacional de Colombia · Análisis Geoespacial, 2026-II.

## Material complementario

- `main.tex`, `Secciones/`, `Anexos/`: fuentes LaTeX.
- `Figuras/`, `Tablas/`: resultados y material gráfico.
- `referencias.bib`, `main.bbl`: bibliografía.
- `cartografia_resultados.gpkg`: cartografía de la fase inicial de exportación.
- [Notebook 12](../Notebooks/12_Siniestralidad_vial_modelacion_espacial.ipynb): análisis estadístico.

La síntesis definitiva del artículo está en [sintesis_final.pdf](Figuras/sintesis_final.pdf) y [sintesis_final.csv](Tablas/sintesis_final.csv). El script de exportación y la última salida guardada del notebook conservan la síntesis anterior basada en HH; no reconstruyen la síntesis definitiva basada en intensidad y residuos NB2.

El BYM2 es exploratorio por una divergencia; LISA no identifica unidades significativas tras FDR. La intensidad territorial no equivale a riesgo vial. La temporalidad de algunas fuentes y la bibliografía requieren verificación adicional. Las muestras posteriores se conservan localmente.

Para compilar, ejecutar `pdflatex main.tex` dos veces desde esta carpeta (se incluye `main.bbl`).
