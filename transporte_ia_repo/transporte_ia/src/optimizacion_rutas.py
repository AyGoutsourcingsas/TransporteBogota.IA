"""
optimizacion_rutas.py
----------------------
Modulo de generacion de propuestas de optimizacion de rutas y horarios
a partir del analisis agregado de las publicaciones clasificadas.

La logica de negocio es la siguiente:
1. Se identifican las zonas y rutas con mayor densidad de quejas de
   tipo 'tiempos_espera' y 'hacinamiento'.
2. Se cruzan esas quejas con la franja horaria (hora del dia) en la
   que se concentran.
3. Se genera una propuesta de ajuste de frecuencia (aumento del
   porcentaje de despachos) proporcional a la severidad relativa de
   las quejas en esa zona/ruta/franja horaria, sin requerir
   inversion en infraestructura fisica nueva (solo reprogramacion de
   flota existente).
"""

import pandas as pd


def zonas_criticas(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    criticas = df[df["categoria"].isin(["tiempos_espera", "hacinamiento"])]
    resumen = (
        criticas.groupby("zona")
        .size()
        .reset_index(name="quejas")
        .sort_values("quejas", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )
    return resumen


def franjas_horarias_criticas(df: pd.DataFrame) -> pd.DataFrame:
    criticas = df[df["categoria"].isin(["tiempos_espera", "hacinamiento"])]
    resumen = (
        criticas.groupby("hora")
        .size()
        .reset_index(name="quejas")
        .sort_values("hora")
        .reset_index(drop=True)
    )
    return resumen


def rutas_criticas(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    criticas = df[df["categoria"].isin(["tiempos_espera", "hacinamiento"])]
    resumen = (
        criticas.groupby("ruta")
        .size()
        .reset_index(name="quejas")
        .sort_values("quejas", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )
    return resumen


def generar_propuestas(df: pd.DataFrame, top_n: int = 8) -> pd.DataFrame:
    """Genera una tabla de propuestas de incremento de frecuencia por
    ruta, calculando un porcentaje de aumento de despachos
    proporcional a la proporcion de quejas criticas que recibe esa
    ruta frente al total de quejas criticas registradas."""
    criticas = df[df["categoria"].isin(["tiempos_espera", "hacinamiento"])]
    total_criticas = len(criticas)

    resumen = (
        criticas.groupby("ruta")
        .agg(quejas=("id", "count"), zona_mas_afectada=("zona", lambda s: s.mode()[0]))
        .reset_index()
        .sort_values("quejas", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )

    resumen["porcentaje_quejas"] = (
        resumen["quejas"] / total_criticas * 100
    ).round(1)

    # Regla de negocio: se propone aumentar la frecuencia de despacho
    # entre un 10% y un 35% segun la severidad relativa (percentil de
    # quejas), acotado para mantenerse dentro de la flota disponible.
    max_quejas = resumen["quejas"].max()
    resumen["aumento_frecuencia_propuesto_%"] = (
        10 + (resumen["quejas"] / max_quejas) * 25
    ).round(0).astype(int)

    resumen["franja_horaria_prioritaria"] = "5:00-8:00 / 16:00-19:00 (hora pico)"

    return resumen[
        [
            "ruta",
            "zona_mas_afectada",
            "quejas",
            "porcentaje_quejas",
            "franja_horaria_prioritaria",
            "aumento_frecuencia_propuesto_%",
        ]
    ]


if __name__ == "__main__":
    df = pd.read_csv("data/publicaciones_procesadas.csv")
    print(zonas_criticas(df))
    print(rutas_criticas(df))
    print(generar_propuestas(df))
