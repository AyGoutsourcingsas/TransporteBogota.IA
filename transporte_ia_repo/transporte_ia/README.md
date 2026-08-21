# Optimización del Transporte Público en Bogotá con IA

Estudio de caso — Curso de Inteligencia Artificial, UNIMINUTO.

Plataforma que recolecta y analiza publicaciones de redes sociales y foros
ciudadanos sobre TransMilenio y SITP para identificar patrones de quejas
(tiempos de espera, hacinamiento, seguridad, puntualidad, información,
limpieza) y generar propuestas de optimización de frecuencia de despacho
por ruta, zona y franja horaria — sin requerir inversión en infraestructura
física nueva.

## Estructura del repositorio

```
transporte_ia/
├── src/
│   ├── data_collection.py      # Recolección / generación del dataset
│   ├── analisis_texto.py       # Limpieza, tokenización, sentimiento
│   ├── optimizacion_rutas.py   # Generación de propuestas
│   ├── visualizacion.py        # Gráficas del informe
│   └── main.py                 # Orquestador del pipeline completo
├── tests/
│   ├── test_data_collection.py
│   ├── test_analisis_texto.py
│   └── test_optimizacion_rutas.py
├── data/                        # CSV generados por el pipeline
├── outputs/                     # Tablas y gráficas resultantes
├── requirements.txt
└── README.md
```

## Instalación

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Ejecución del pipeline completo

```bash
python src/main.py
```

## Ejecución de las pruebas automatizadas (PyTest + Hypothesis)

```bash
python -m pytest tests/ -v
```

## Autor

Alan Giraldo — Solnex · UNIMINUTO, Ingeniería de Sistemas.
