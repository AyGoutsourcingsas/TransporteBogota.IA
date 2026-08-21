"""
visualizacion.py
-----------------
Genera las graficas utilizadas en el informe final: distribucion de
categorias de quejas, sentimiento general, quejas por franja horaria,
zonas mas criticas y palabras mas frecuentes.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PALETA = ["#2E5266", "#6E8898", "#9FB1BC", "#D3D0CB", "#E2C044", "#C8553D", "#8B2635"]

plt.rcParams.update({
    "font.size": 11,
    "axes.edgecolor": "#444444",
    "axes.titleweight": "bold",
})


def grafico_categorias(df: pd.DataFrame, ruta_salida: str):
    conteo = df["categoria"].value_counts()
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.bar(conteo.index, conteo.values, color=PALETA[0])
    ax.set_title("Distribucion de publicaciones por categoria de problema")
    ax.set_ylabel("Numero de publicaciones")
    ax.set_xlabel("Categoria")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)


def grafico_sentimiento(df: pd.DataFrame, ruta_salida: str):
    conteo = df["sentimiento"].value_counts()
    colores = {"negativo": "#C8553D", "neutro": "#9FB1BC", "positivo": "#2E5266"}
    fig, ax = plt.subplots(figsize=(5.5, 4.2))
    ax.pie(
        conteo.values,
        labels=conteo.index,
        autopct="%1.1f%%",
        colors=[colores.get(c, "#888") for c in conteo.index],
        startangle=90,
    )
    ax.set_title("Distribucion del sentimiento general")
    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)


def grafico_horas(df: pd.DataFrame, ruta_salida: str):
    criticas = df[df["categoria"].isin(["tiempos_espera", "hacinamiento"])]
    conteo = criticas.groupby("hora").size().reindex(range(4, 23), fill_value=0)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(conteo.index, conteo.values, marker="o", color="#C8553D", linewidth=2)
    ax.axvspan(5, 8, color="#E2C044", alpha=0.25, label="Hora pico AM")
    ax.axvspan(16, 19, color="#E2C044", alpha=0.25, label="Hora pico PM")
    ax.set_title("Quejas criticas (espera / hacinamiento) por hora del dia")
    ax.set_xlabel("Hora del dia")
    ax.set_ylabel("Numero de quejas")
    ax.legend()
    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)


def grafico_zonas(zonas_df: pd.DataFrame, ruta_salida: str):
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.barh(zonas_df["zona"][::-1], zonas_df["quejas"][::-1], color=PALETA[1])
    ax.set_title("Top 10 zonas / estaciones con mas quejas criticas")
    ax.set_xlabel("Numero de quejas")
    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)


def grafico_palabras(palabras_df: pd.DataFrame, ruta_salida: str):
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.barh(palabras_df["palabra"][::-1], palabras_df["frecuencia"][::-1], color=PALETA[4])
    ax.set_title("Palabras mas frecuentes en las publicaciones analizadas")
    ax.set_xlabel("Frecuencia")
    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)


def grafico_propuestas(propuestas_df: pd.DataFrame, ruta_salida: str):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(
        propuestas_df["ruta"][::-1],
        propuestas_df["aumento_frecuencia_propuesto_%"][::-1],
        color="#2E5266",
    )
    ax.set_title("Aumento de frecuencia de despacho propuesto por ruta")
    ax.set_xlabel("Aumento propuesto (%)")
    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)
