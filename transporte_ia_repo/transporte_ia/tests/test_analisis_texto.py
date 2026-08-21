import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pandas as pd
from hypothesis import given, strategies as st, settings
from analisis_texto import (
    limpiar_texto,
    tokenizar,
    puntaje_sentimiento,
    etiquetar_sentimiento,
    procesar_dataframe,
)


def test_limpiar_texto_quita_url_y_puntuacion():
    texto = "¡El bus del SITP tardo 30 min! Ver http://ejemplo.com"
    limpio = limpiar_texto(texto)
    assert "http" not in limpio
    assert "!" not in limpio
    assert limpio == limpio.lower()


def test_tokenizar_quita_stopwords():
    tokens = tokenizar("el bus de la ruta llego tarde")
    assert "el" not in tokens
    assert "de" not in tokens
    assert "la" not in tokens
    assert "bus" in tokens


def test_etiquetar_sentimiento_umbrales():
    assert etiquetar_sentimiento(3) == "positivo"
    assert etiquetar_sentimiento(-2) == "negativo"
    assert etiquetar_sentimiento(0) == "neutro"


def test_procesar_dataframe_agrega_columnas():
    df = pd.DataFrame({"texto": ["El bus se demoro mucho en la estacion"]})
    resultado = procesar_dataframe(df)
    for col in ["texto_limpio", "tokens", "puntaje_sentimiento", "sentimiento"]:
        assert col in resultado.columns


@given(texto=st.text(min_size=0, max_size=200))
@settings(max_examples=50, deadline=None)
def test_limpiar_texto_nunca_falla(texto):
    """Propiedad: limpiar_texto debe aceptar cualquier cadena de texto
    (incluidas cadenas vacias o con caracteres especiales) sin lanzar
    excepciones, y siempre debe devolver una cadena."""
    resultado = limpiar_texto(texto)
    assert isinstance(resultado, str)


@given(tokens=st.lists(st.sampled_from(
    ["demoro", "espera", "buen", "rapido", "bus", "estacion"]
), min_size=0, max_size=20))
@settings(max_examples=30, deadline=None)
def test_puntaje_sentimiento_es_consistente(tokens):
    """Propiedad: el puntaje de sentimiento debe ser deterministico:
    calcularlo dos veces sobre la misma lista de tokens produce
    siempre el mismo resultado."""
    p1 = puntaje_sentimiento(tokens)
    p2 = puntaje_sentimiento(tokens)
    assert p1 == p2
