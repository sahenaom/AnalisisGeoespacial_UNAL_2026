# Territorio, movilidad y accesibilidad en Medellín

**Autor:** Santiago Henao Mejía  
Ingeniero Civil – Especialista en Vías y Transporte  
Maestría en Infraestructura y Sistemas de Transporte

**Curso:** Análisis Geoespacial – 2026-II  
**Profesor:** Edier Vicente Aristizábal Giraldo  
Universidad Nacional de Colombia – Facultad de Minas – Sede Medellín

## Pregunta de investigación

¿Cómo se relacionan espacialmente las condiciones territoriales con la accesibilidad y la movilidad en Medellín?

## Descripción del proyecto

El proyecto explora las relaciones espaciales entre las condiciones territoriales, la distribución de oportunidades urbanas, la accesibilidad por redes y la movilidad observada en Medellín.

Se plantea como un antecedente metodológico para la investigación de corredores urbanos, mediante la integración de información geográfica y herramientas de análisis espacial.

## Dimensiones de análisis

| Dimensión | Componentes |
|---|---|
| Territorio | Topografía, pendientes, población y condiciones socioeconómicas. |
| Movilidad | Infraestructura vial, transporte público y patrones de desplazamiento. |
| Accesibilidad | Distribución de oportunidades, equipamientos y conectividad por redes. |

## Datos

| Tipo de información | Capa o componente |
|---|---|
| Puntos (0D) | Equipamientos y elementos del sistema de transporte. |
| Líneas (1D) | Red vial y redes de transporte público. |
| Áreas (2D) | Unidades territoriales y variables socioeconómicas. |
| Superficies ráster | Modelo digital del terreno y pendientes. |
| Matrices | Información de movilidad y relaciones origen-destino. |

Las fuentes, características y condiciones de disponibilidad de los datos se documentan en el [inventario de datos](docs/INVENTARIO_DATOS.md).

## Metodología

El proyecto se desarrolla mediante una secuencia de análisis geoespaciales implementados en Jupyter Notebooks:

1. Adquisición y preparación de datos.
2. Caracterización territorial.
3. Análisis de patrones espaciales de puntos.
4. Caracterización del transporte público colectivo.
5. Análisis de áreas y relaciones espaciales.
6. Análisis de accesibilidad mediante redes.
7. Análisis de movilidad.
8. Integración e interpretación de resultados.

La metodología se complementará progresivamente con las herramientas de análisis espacial abordadas durante el curso.

## Notebooks

| Archivo | Contenido |
|---|---|
| [00 - Adquisición de datos](Notebooks/00_Adquisicion_datos.ipynb) | Inventario y preparación de insumos. |
| [01 - Caracterización territorial](Notebooks/01_Caracterizacion_territorial.ipynb) | Condiciones físicas y socioeconómicas. |
| [02 - Análisis de puntos](Notebooks/02_Analisis_puntos.ipynb) | Distribución espacial de elementos urbanos. |
| [02B - Transporte público colectivo](Notebooks/02B_Transporte_publico_colectivo.ipynb) | Caracterización del transporte colectivo. |
| [03 - Análisis de áreas](Notebooks/03_Analisis_areas.ipynb) | Análisis de unidades territoriales. |
| [04 - Accesibilidad por redes](Notebooks/04_Accesibilidad_redes.ipynb) | Relaciones de conectividad y acceso. |
| [05 - Análisis de movilidad](Notebooks/05_Analisis_movilidad.ipynb) | Patrones de desplazamiento. |

## Organización del repositorio

| Carpeta | Contenido |
|---|---|
| [Datos/](Datos/) | Insumos y metadatos. |
| [Notebooks/](Notebooks/) | Desarrollo de los análisis geoespaciales. |
| [Resultados/](Resultados/) | Mapas, figuras, tablas y capas. |
| [Exploratorio/](Exploratorio/) | Análisis preliminares y antecedentes. |
| [Presentaciones/](Presentaciones/) | Presentaciones académicas del proyecto. |
| [Articulo/](Articulo/) | Manuscrito científico previsto. |
| [docs/](docs/) | Documentación técnica y metodológica. |

## Alcance y estado del proyecto

El proyecto se encuentra en desarrollo durante el semestre 2026-II.

Los análisis constituyen una aproximación metodológica al estudio de las relaciones entre territorio, movilidad y accesibilidad. No representan todavía una evaluación definitiva de corredores urbanos ni permiten establecer relaciones causales.

## Reproducibilidad

<details>
<summary>Configuración del entorno y ejecución de los análisis</summary>

1. Clonar el repositorio y disponer de los insumos autorizados descritos en `docs/INVENTARIO_DATOS.md`.

2. Crear el entorno de trabajo mediante Conda:

   ```bash
   conda env create -f environment.yml
   ```

   Alternativamente, en Windows se ha utilizado:

   ```bash
   conda create -n geoespacial2026 --override-channels -c conda-forge python=3.12 pandas numpy geopandas rasterio shapely pyproj matplotlib ipykernel openpyxl -y
   ```

3. Abrir el repositorio en Visual Studio Code y seleccionar el entorno `geoespacial2026` en Jupyter.

4. Utilizar `config.example.json` como referencia para configurar las rutas de los datos. La disposición local prevista ubica la biblioteca de datos dos niveles por encima del repositorio. Si es necesario, adaptar las rutas mediante `config.local.json`, sin publicar la configuración privada.

5. Ejecutar el notebook `00_Adquisicion_datos.ipynb` y verificar la disponibilidad de los insumos antes de continuar con los análisis.

Los datos originales se conservan sin modificaciones. Los archivos de gran tamaño y aquellos sujetos a restricciones de redistribución no se incluyen en el repositorio.

La disponibilidad de los insumos, los permisos de redistribución y la reproducibilidad de los resultados están sujetos a verificación.

</details>