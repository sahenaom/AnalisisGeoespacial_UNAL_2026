# Inventario de datos

Inventario preliminar basado en los nombres de archivos del CSV local y en el registro de copias del 8 de diciembre de 2026. Las rutas son relativas a `2026-II`; no acreditan por sí solas origen, vigencia, calidad ni licencia. Los datos de viajes individuales permanecen fuera de GitHub.

| Identificador | Ruta | Observaciones |
|---|---|---|
| dem | `DEM_MED/DEM_VALLE.tif` | Modelo de elevación; confirmar DTM, unidades y fuente |
| manzanas | `Datos_Geograficos/DANE_CNPV_2018/Manzanas_AMVA_CNPV2018.gpkg` | Censo 2018; revisar atributos y capas |
| equipamientos | `Datos_Geograficos/Insumos_Accesibilidad/Equipamientos_DANE_2024_AMVA.geojson` | Equipamientos; fuente y fecha por validar |
| unidades_economicas | `Datos_Geograficos/Insumos_Accesibilidad/Unidades_economicas_AMVA.geojson` | Actividades económicas; no equivale a empleos |
| macrozonas | `EOD_2025_AMVA/Macrozonas_EOD_2025_depuradas.geojson` | Geometría derivada; contrastar con zonificación original |
| matriz_od | `EOD_2025_AMVA/Matriz_OD_2025_AMVA.xlsx` | Matriz agregada; confirmar definición de viajes y ponderación |
| estaciones | `Transporte Ferroviario/Desarrollo_computacional/EOD_2025_AMVA/Red_Metro/Estaciones_existentes_GeoMedellin.geojson` | Estaciones existentes; revisar vigencia y cobertura |
| lineas | `Transporte Ferroviario/Desarrollo_computacional/EOD_2025_AMVA/Red_Metro/Lineas_existentes_GeoMedellin.geojson` | Líneas existentes; no incorporar Línea U propuesta |
| limites | `Transporte Ferroviario/Desarrollo_computacional/EOD_2025_AMVA/Figuras_capitulo_1/Limites_municipales_completos.geojson` | Límites municipales; verificar fuente y atributos |
| vial | `Datos_Geograficos/Red_Vial/Vias_GeoMedellin_3116.json` | Comprobar formato real y CRS; no asumir por nombre |
| peatonal | `Datos_Geograficos/Red_peatonal_OSM/Calles_y_senderos_OSM.json` | Comprobar formato real y topología de red |

## Pendientes

- Documentar proveedor, enlace o mecanismo de adquisición, fecha, licencia, CRS, cobertura y unidad de cada variable.
- Obtener barrios, estratificación y otras capas faltantes; verificar disponibilidad de datos de empleo.
- Confirmar si el DEM corresponde a terreno desnudo, datum vertical, resolución real y valores NoData.
- Verificar correspondencia de matriz OD con zonas y periodo de encuesta; distinguir datos agregados de registros individuales.
- Mantener fuentes originales y resultados derivados separados; no publicar información restringida.
