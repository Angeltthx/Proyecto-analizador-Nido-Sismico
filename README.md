\# Nido sísmico de Bucaramanga



Análisis de 26 años de actividad sísmica en el nido de Bucaramanga

(Mesa de Los Santos, Santander), una de las zonas de sismos de

profundidad intermedia más activas del mundo.



\## Pregunta



¿Qué tan concentrada está realmente la actividad del nido, en

profundidad y en superficie?



\## Hallazgos



\- \*\*El 90,8% de los eventos ocurre entre 140 y 180 km de profundidad.\*\*

&#x20; 1.148 de 1.264 sismos caben en una franja de 40 km de espesor.

\- \*\*9 de los 10 sismos más fuertes tienen epicentro bajo Cepitá o

&#x20; Aratoca\*\*, dos municipios vecinos.

\- \*\*El catálogo está truncado por abajo.\*\* El 90% de los eventos son de

&#x20; magnitud ≥ 2,5, lo contrario de lo que predice la relación de

&#x20; Gutenberg-Richter. El catálogo global del USGS no captura la

&#x20; sismicidad menor del nido.

\- \*\*La caída de eventos entre 2009 y 2013 parece un artefacto del

&#x20; catálogo, no un cambio geológico.\*\* El conteo anual baja a la cuarta

&#x20; parte mientras la profundidad media se mantiene estable.



\## Arquitectura



API del USGS → extracción → CSV → carga incremental → SQLite →

consultas SQL → dashboard



\## Stack



Python · pandas · requests · SQLAlchemy · SQLite · Streamlit



\## Decisiones de diseño



\- \*\*Carga idempotente:\*\* el id de evento del USGS es la llave primaria,

&#x20; así que recargar no duplica registros.

\- \*\*Paginación por año:\*\* evita el límite de resultados por consulta

&#x20; de la API.

\- \*\*Capa de abstracción sobre la base de datos:\*\* migrar a PostgreSQL

&#x20; es cambiar una línea.



\## Uso



&#x20;   pip install -r requirements.txt

&#x20;   python extraer\_nido.py

&#x20;   python cargar\_bd.py

&#x20;   streamlit run app.py



\## Limitaciones y trabajo futuro



\- Contrastar con el catálogo del Servicio Geológico Colombiano, que

&#x20; tiene estaciones en el terreno y debería registrar eventos menores.

\- Revisar los registros con profundidad exactamente 33,0 km: posible

&#x20; valor centinela del catálogo, no dato real.

\- Actualización automática programada y despliegue del dashboard.



\## Fuente



USGS Earthquake Catalog — https://earthquake.usgs.gov/fdsnws/event/1/

