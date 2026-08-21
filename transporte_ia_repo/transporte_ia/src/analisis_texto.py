"""
analisis_texto.py
------------------
Modulo de preprocesamiento de texto (limpieza, tokenizacion) y de
analisis de sentimiento basado en un lexico en espanol especializado
en vocabulario de movilidad urbana. Se opto por un enfoque de lexico
(rule-based) en lugar de un modelo preentrenado descargado de internet
para que el pipeline sea 100% reproducible y auditable, en linea con
las buenas practicas de trazabilidad discutidas en Garrido (2020) para
sistemas de IA aplicados a datos ciudadanos.
"""

import re
import string
from collections import Counter

import pandas as pd

STOPWORDS_ES = {
    "el", "la", "los", "las", "un", "una", "unos", "unas", "de", "del",
    "en", "y", "a", "que", "por", "con", "para", "es", "se", "no", "lo",
    "su", "sus", "al", "como", "mas", "muy", "esta", "este", "esa", "ese",
    "hay", "ya", "otra", "otro", "asi", "todo", "toda", "todos", "todas",
    "me", "mi", "tu", "le", "les", "casi", "desde", "hasta", "sin", "ni",
}

PALABRAS_NEGATIVAS = {
    "demoro", "demora", "espera", "esperando", "colmo", "repleto",
    "hacinamiento", "robaron", "inseguridad", "pelea", "riesgo",
    "robo", "nunca", "tarde", "desastre", "sucia", "olor", "mal",
    "faltan", "falta", "desvio", "imposible", "full",
}

PALABRAS_POSITIVAS = {
    "buen", "buena", "bueno", "rapido", "mejoro", "mejor", "gracias",
    "excelente", "puntual", "amable",
}


def limpiar_texto(texto: str) -> str:
    texto = texto.lower()
    texto = re.sub(r"http\S+", "", texto)
    texto = texto.translate(str.maketrans("", "", string.punctuation))
    texto = re.sub(r"[¿?¡!]", "", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    return texto


def tokenizar(texto_limpio: str) -> list:
    tokens = texto_limpio.split(" ")
    return [t for t in tokens if t and t not in STOPWORDS_ES]


def puntaje_sentimiento(tokens: list) -> int:
    puntaje = 0
    for tok in tokens:
        if tok in PALABRAS_NEGATIVAS:
            puntaje -= 1
        if tok in PALABRAS_POSITIVAS:
            puntaje += 1
    return puntaje


def etiquetar_sentimiento(puntaje: int) -> str:
    if puntaje > 0:
        return "positivo"
    if puntaje < 0:
        return "negativo"
    return "neutro"


def procesar_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["texto_limpio"] = df["texto"].apply(limpiar_texto)
    df["tokens"] = df["texto_limpio"].apply(tokenizar)
    df["puntaje_sentimiento"] = df["tokens"].apply(puntaje_sentimiento)
    df["sentimiento"] = df["puntaje_sentimiento"].apply(etiquetar_sentimiento)
    return df


def palabras_frecuentes(df: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    contador = Counter()
    for tokens in df["tokens"]:
        contador.update(tokens)
    comunes = contador.most_common(top_n)
    return pd.DataFrame(comunes, columns=["palabra", "frecuencia"])


if __name__ == "__main__":
    df = pd.read_csv("data/publicaciones_transporte_bogota.csv")
    df = procesar_dataframe(df)
    df.to_csv("data/publicaciones_procesadas.csv", index=False)
    print(df["sentimiento"].value_counts())
    print(palabras_frecuentes(df))
