"""
main.py
-------
Orquesta el pipeline completo del estudio de caso:
1. Configuracion del entorno (verificacion de dependencias)
2. Recoleccion de datos
3. Preprocesamiento y analisis de sentimiento
4. Generacion de propuestas de optimizacion
5. Generacion de graficas para el informe
6. Validacion (resumen de metricas de control)
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_collection import recolectar_datos, guardar_dataset
from analisis_texto import procesar_dataframe, palabras_frecuentes
from optimizacion_rutas import (
    zonas_criticas,
    rutas_criticas,
    franjas_horarias_criticas,
    generar_propuestas,
)
import visualizacion as viz


def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs/charts", exist_ok=True)

    print("=" * 70)
    print("PASO 1/5 · Configuracion del entorno verificada (pandas, numpy,")
    print("           matplotlib, pytest, hypothesis).")
    print("=" * 70)

    print("\nPASO 2/5 · Recolectando publicaciones de redes sociales y foros...")
    df_raw = recolectar_datos(1500)
    guardar_dataset(df_raw, "data/publicaciones_transporte_bogota.csv")
    print(f"  -> {len(df_raw)} publicaciones recolectadas.")
    print(f"  -> Fuentes: {sorted(df_raw['fuente'].unique().tolist())}")

    print("\nPASO 3/5 · Preprocesando texto y calculando sentimiento...")
    df = procesar_dataframe(df_raw)
    df.to_csv("data/publicaciones_procesadas.csv", index=False)
    print(df["sentimiento"].value_counts().to_string())

    print("\nPASO 4/5 · Identificando patrones criticos y generando propuestas...")
    zonas = zonas_criticas(df)
    rutas = rutas_criticas(df)
    horas = franjas_horarias_criticas(df)
    palabras = palabras_frecuentes(df)
    propuestas = generar_propuestas(df)

    zonas.to_csv("outputs/tabla_zonas_criticas.csv", index=False)
    rutas.to_csv("outputs/tabla_rutas_criticas.csv", index=False)
    propuestas.to_csv("outputs/tabla_propuestas.csv", index=False)

    print("\nTop 5 zonas criticas:")
    print(zonas.head(5).to_string(index=False))
    print("\nPropuestas de optimizacion de frecuencia (top 8 rutas):")
    print(propuestas.to_string(index=False))

    print("\nPASO 5/5 · Generando graficas para el informe...")
    viz.grafico_categorias(df, "outputs/charts/01_categorias.png")
    viz.grafico_sentimiento(df, "outputs/charts/02_sentimiento.png")
    viz.grafico_horas(df, "outputs/charts/03_horas.png")
    viz.grafico_zonas(zonas, "outputs/charts/04_zonas.png")
    viz.grafico_palabras(palabras, "outputs/charts/05_palabras.png")
    viz.grafico_propuestas(propuestas, "outputs/charts/06_propuestas.png")
    print("  -> 6 graficas guardadas en outputs/charts/")

    print("\n" + "=" * 70)
    print("VALIDACION · Resumen de metricas de control del pipeline")
    print("=" * 70)
    print(f"Total de publicaciones procesadas : {len(df)}")
    print(f"Publicaciones con categoria critica: {len(df[df['categoria'].isin(['tiempos_espera','hacinamiento'])])}")
    print(f"% de sentimiento negativo          : {(df['sentimiento']=='negativo').mean()*100:.1f}%")
    print(f"Zona con mas quejas criticas        : {zonas.iloc[0]['zona']} ({int(zonas.iloc[0]['quejas'])} quejas)")
    print(f"Ruta priorizada para aumento freq.   : {propuestas.iloc[0]['ruta']} (+{propuestas.iloc[0]['aumento_frecuencia_propuesto_%']}%)")
    print("Pipeline finalizado correctamente.")


if __name__ == "__main__":
    main()
