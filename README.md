# Análisis geoespacial de Medellín — 2026-II

**Artículo final:** Distribución espacial y factores territoriales asociados a la siniestralidad vial en Medellín, 2025: un análisis geoespacial multiescalar.

## Entrega final

- **[Descargar artículo científico (PDF)](https://github.com/sahenaom/AnalisisGeoespacial_UNAL_2026/raw/refs/heads/main/Distribucion_espacial_de_la_siniestralidad_vial_en_Medellin_2025.pdf)**
- **[Presentación final (PowerPoint)](Presentaciones/02_Presentaci%C3%B3n_final.pptx)**
- [Presentación inicial](Presentaciones/01_Presentacion_inicial.pptx)
- [Notebook del artículo](Notebooks/12_Siniestralidad_vial_modelacion_espacial.ipynb)

**Autor:** Santiago Henao Mejía — Ingeniero Civil, Especialista en Vías y Transporte. Maestría en Infraestructura y Sistemas de Transporte.  
**Curso:** Análisis Geoespacial, 2026-II.  
**Profesor:** Edier Vicente Aristizábal Giraldo.  
**Institución:** Universidad Nacional de Colombia, Facultad de Minas, Sede Medellín.

## Pregunta y objetivo de la fase exploratoria

¿Cómo se relacionan espacialmente las condiciones territoriales con la accesibilidad y la movilidad en Medellín?

El objetivo es caracterizar e integrar las condiciones territoriales, la distribución de oportunidades, la proximidad y accesibilidad por redes y la movilidad observada, identificando patrones espaciales, asociaciones y sensibilidad al soporte territorial. El proyecto constituye un antecedente metodológico para la investigación de corredores urbanos; no es una evaluación definitiva de dichos corredores.

La fase final (notebook 12) estudia la distribución de siniestros registrados en 2025 y su asociación con densidades territoriales mediante modelos de conteo y análisis espacial. No estima riesgo individual ni causalidad.

## Alcance y datos

Se estudia Medellín con delimitaciones municipales y urbanas diferenciadas y contexto metropolitano cuando lo requieren las redes y los flujos de movilidad. Los soportes de análisis comprenden manzanas censales, mallas de 250, 500 y 1.000 m, barrios, comunas y macrozonas EOD; la cobertura efectiva varía entre productos. Los insumos incluyen población, estratificación, relieve y pendientes, equipamientos, unidades económicas, infraestructura y oferta registrada de transporte público, registros de siniestros y matrices de viajes de la EOD 2025. Véase el [inventario de datos](docs/INVENTARIO_DATOS.md) para fuentes, condiciones de disponibilidad y trazabilidad.

## Cadena de análisis

| Notebook | Contenido |
|---|---|
| [00 — Adquisición de datos](Notebooks/00_Adquisicion_datos.ipynb) | Inventario, lectura, control de insumos y rutas. |
| [01 — Caracterización territorial](Notebooks/01_Caracterizacion_territorial.ipynb) | Población, relieve, pendientes, estratos y delimitaciones. |
| [02 — Análisis de puntos](Notebooks/02_Analisis_puntos.ipynb) | Centrografía, cuadrantes, KDE, vecino próximo y funciones F, G, K y L. |
| [02B — Transporte público colectivo](Notebooks/02B_Transporte_publico_colectivo.ipynb) | Oferta registrada, rutas, paraderos y cobertura geométrica potencial. |
| [02C — Modelos estadísticos](Notebooks/02C_Modelos_estadisticos.ipynb) | Modelización estadística y diagnóstico. |
| [03 — Análisis de áreas](Notebooks/03_Analisis_areas.ipynb) | Autocorrelación, relaciones bivariadas, regresión y efectos espaciales. |
| [03B — Cartografía temática](Notebooks/03B_Cartografia_tematica.ipynb) | Clasificación, leyendas comparables y sensibilidad multiescalar. |
| [03C — Clustering y regionalización](Notebooks/03C_Clustering_regionalizacion.ipynb) | Tipologías, agrupamiento, regionalización y sensibilidad. |
| [04 — Accesibilidad por redes](Notebooks/04_Accesibilidad_redes.ipynb) | Proximidad euclidiana y análisis de red en la ventana piloto. |
| [05 — Movilidad](Notebooks/05_Analisis_movilidad.ipynb) | EOD 2025, generación y atracción, flujos y líneas de deseo. |
| [06 — Integración territorial](Notebooks/06_Integracion_territorial.ipynb) | Asociaciones entre dimensiones y síntesis multiescalar. |
| [06B — Análisis barrial y MAUP](Notebooks/06B_Analisis_barrial_MAUP.ipynb) | Comparación de soportes y sensibilidad a la agregación territorial. |
| [07 — Heterogeneidad espacial](Notebooks/07_Heterogeneidad_espacial.ipynb) | Variación espacial de relaciones y modelos locales; MGWR opcional no ejecutado. |
| [08 — Modelos espaciales avanzados](Notebooks/08_Modelos_espaciales_avanzados.ipynb) | Modelos de rezagos, dependencia y efectos latentes espaciales; consultar diagnósticos de cada ajuste. |
| [09 — Geoestadística](Notebooks/09_Geoestadistica.ipynb) | Análisis geoestadístico y evaluación de modelos. |
| [10 — Sensores remotos y GEE](Notebooks/10_Sensores_remotos_GEE.ipynb) | Flujo preparado; ejecución satelital bloqueada por dependencia no instalada. |
| [11 — Bases espaciales y geovisualización](Notebooks/11_Bases_datos_espaciales_geovisualizacion.ipynb) | Inventario, consultas, síntesis territorial, análisis por manzanas y visor. |
| [12 — Siniestralidad vial](Notebooks/12_Siniestralidad_vial_modelacion_espacial.ipynb) | Modelos Poisson y NB2, Moran, LISA, sensibilidad multiescalar y BYM2 exploratorio. |

## Resultados y organización

La entrega reúne 18 notebooks principales y un notebook exploratorio. Los resultados tabulares y cartográficos se conservan junto con el manuscrito final.

- [Datos/](Datos/): organización de insumos y metadatos; los datos originales o restringidos no se redistribuyen automáticamente.
- [Notebooks/](Notebooks/): código, explicaciones y resultados de ejecución.
- [Resultados/Tablas/](Resultados/Tablas/): resultados tabulares y controles.
- [Resultados/Mapas/](Resultados/Mapas/): cartografía, figuras PNG/SVG y visores HTML.
- [Exploratorio/](Exploratorio/): ejercicios y antecedentes.
- [Articulo/](Articulo/): artículo final, fuentes LaTeX y resultados complementarios.
- [Presentaciones/](Presentaciones/): materiales de sustentación.
- [docs/](docs/): inventario, bitácora, decisiones y plan de investigación.

Productos de cierre: [matriz para el informe](Resultados/Tablas/11_matriz_informe.csv), [selección de figuras](Resultados/Tablas/11_seleccion_figuras.csv), [metadatos de síntesis](Datos/Metadatos/11_cierre_geoespacial.json) y [visor territorial](Resultados/Mapas/11/11_Visor_territorial.html) (descargar y abrir localmente si GitHub muestra el código HTML).

## Reproducibilidad

Entorno de ejecución observado: Windows 11 de 64 bits, Miniconda, Python 3.12.16 y paquetes de conda-forge. El archivo [`environment.yml`](environment.yml) recoge las versiones identificadas mediante auditoría de importaciones en los 17 notebooks; `openpyxl` e `ipykernel` se incluyen por su función en la lectura de Excel y la ejecución en Jupyter, sin versión comprobada. No constituye un lockfile ni ha sido probado mediante una instalación limpia independiente.

1. Clonar el repositorio y obtener los insumos autorizados según `docs/INVENTARIO_DATOS.md`.
2. Crear un entorno en una terminal con Conda disponible: `conda env create -f environment.yml`.
3. Activar `geoespacial2026` y seleccionarlo como kernel Jupyter en VS Code.
4. Consultar `config.example.json` para adaptar rutas y crear, si se requiere, `config.local.json` sin publicar rutas privadas.
5. Ejecutar el notebook 00 para verificar insumos y seguir la cadena de análisis, respetando las dependencias entre notebooks y las configuraciones particulares. No es necesario reinstalar el entorno original si ya funciona.

El notebook 12 requiere además PyMC, ArviZ y PyTensor, cuyas versiones no están fijadas en el entorno publicado. Los insumos originales y procesados deben recuperarse o reconstruirse localmente. El entorno base no incluye `libpysal`, `mgwr` ni `earthengine-api`, ausentes durante la ejecución auditada. La forma alfa del 02 fue omitida; MGWR del 07 no se ajustó; el 10 no obtuvo productos satelitales. El 11 registra la omisión de la integración satelital. Estas extensiones podrían habilitarse en un entorno separado si se amplía la investigación; Earth Engine requiere además acceso, proyecto habilitado y autenticación. El ejemplo PostGIS del 11 no se ejecutó.

## Interpretación y limitaciones

Los resultados son descriptivos y asociativos, no causales. Deben distinguirse las distancias geométricas de los recorridos por red, la proximidad potencial del acceso efectivo, la oferta autorizada del servicio observado, la estratificación del ingreso y la población residente asociada a una unidad de la población efectivamente privada de un servicio. Los registros de siniestros no equivalen a tasas de riesgo sin exposición. Los indicadores agregados dependen del soporte territorial, los umbrales, la cobertura de datos y la delimitación; no se atribuyen valores de movilidad de macrozonas a individuos ni a manzanas sin una metodología de desagregación validada. La síntesis de proximidad usa cuatro dimensiones (salud, educación, bus y estaciones), sin pesos, y controles de sensibilidad. Los resultados que se incorporen al artículo deberán contrastarse con los diagnósticos, supuestos y archivos de salida correspondientes.

**Estado:** entrega académica final publicada; reproducibilidad independiente y validación adicional pendientes.
