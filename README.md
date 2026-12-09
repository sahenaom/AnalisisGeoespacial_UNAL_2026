# Territorio, movilidad y accesibilidad en Medellín

Proyecto del curso Análisis Geoespacial, Universidad Nacional de Colombia, 2026-II.

**Pregunta:** ¿Cómo se relacionan espacialmente las condiciones territoriales con la accesibilidad y la movilidad en Medellín?

Se propone integrar indicadores territoriales, distribución de oportunidades, accesibilidad por redes y movilidad observada. El trabajo es un antecedente metodológico para investigación de corredores urbanos; no constituye todavía una evaluación de corredores ni demuestra causalidad.

## Ejecución

1. Clonar el repositorio y disponer de los insumos autorizados descritos en `docs/INVENTARIO_DATOS.md`.
2. Crear el entorno con Conda usando `environment.yml`. En Windows se utilizó exitosamente `conda create -n geoespacial2026 --override-channels -c conda-forge python=3.12 pandas numpy geopandas rasterio shapely pyproj matplotlib ipykernel openpyxl -y`.
3. Abrir la carpeta raíz en VS Code. Seleccionar el entorno geoespacial2026 en Jupyter.
4. `config.example.json` contiene rutas relativas a la raíz del repositorio; la disposición local prevista coloca la biblioteca de datos dos niveles arriba. Si la disposición difiere, copiar el ejemplo a `config.local.json` y adaptar las rutas. No publicar la configuración privada.
5. Ejecutar `Notebooks/00_Adquisicion_datos.ipynb` y verificar el inventario antes de avanzar.

## Organización

- `Datos/`: insumos locales y metadatos; datos pesados excluidos de Git.
- `Notebooks/`: cadena de análisis numerada.
- `Resultados/`: mapas, figuras, tablas y capas.
- `Exploratorio/`: antecedente de octubre basado en un DSM, no resultado definitivo.
- `Presentaciones/`: entregas del curso.
- `Articulo/`: manuscrito previsto en LaTeX.
- `docs/`: plan, bitácora, inventario y decisiones.

Los datos originales no se modifican. La disponibilidad de los insumos, permisos de redistribución y reproducibilidad de los resultados aún deben verificarse.
