import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pandas as pd
from hypothesis import given, strategies as st, settings
from data_collection import recolectar_datos
from analisis_texto import procesar_dataframe
from optimizacion_rutas import zonas_criticas, rutas_criticas, generar_propuestas


def _dataset_procesado(n=300):
    df = recolectar_datos(n)
    return procesar_dataframe(df)


def test_zonas_criticas_columnas():
    df = _dataset_procesado()
    resultado = zonas_criticas(df, top_n=5)
    assert list(resultado.columns) == ["zona", "quejas"]
    assert len(resultado) <= 5


def test_zonas_criticas_orden_descendente():
    df = _dataset_procesado()
    resultado = zonas_criticas(df, top_n=10)
    quejas = resultado["quejas"].tolist()
    assert quejas == sorted(quejas, reverse=True)


def test_generar_propuestas_rango_porcentaje():
    df = _dataset_procesado(500)
    propuestas = generar_propuestas(df, top_n=8)
    # Regla de negocio: el aumento propuesto debe mantenerse entre 10% y 35%
    assert (propuestas["aumento_frecuencia_propuesto_%"] >= 10).all()
    assert (propuestas["aumento_frecuencia_propuesto_%"] <= 35).all()


def test_generar_propuestas_no_excede_top_n():
    df = _dataset_procesado(400)
    propuestas = generar_propuestas(df, top_n=3)
    assert len(propuestas) <= 3


@given(n=st.integers(min_value=50, max_value=600))
@settings(max_examples=10, deadline=None)
def test_rutas_criticas_subconjunto_de_rutas_reales(n):
    """Propiedad: toda ruta que aparece en el resumen de rutas
    criticas debe provenir del conjunto de rutas del dataset original,
    para cualquier tamano de muestra n."""
    df = _dataset_procesado(n)
    resumen = rutas_criticas(df, top_n=20)
    assert set(resumen["ruta"]).issubset(set(df["ruta"].unique()))
