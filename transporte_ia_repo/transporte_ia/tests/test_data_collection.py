import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from hypothesis import given, strategies as st, settings
from data_collection import recolectar_datos, ZONAS, RUTAS


def test_recolectar_datos_columnas():
    df = recolectar_datos(50)
    columnas_esperadas = {
        "id", "fecha", "hora", "fuente", "zona", "ruta",
        "categoria", "texto", "likes_o_upvotes",
    }
    assert columnas_esperadas.issubset(set(df.columns))


def test_recolectar_datos_no_vacio():
    df = recolectar_datos(20)
    assert len(df) == 20
    assert df["texto"].str.len().min() > 0


def test_zonas_y_rutas_validas():
    df = recolectar_datos(200)
    assert set(df["zona"].unique()).issubset(set(ZONAS))
    assert set(df["ruta"].unique()).issubset(set(RUTAS))


@given(n=st.integers(min_value=1, max_value=300))
@settings(max_examples=15, deadline=None)
def test_recolectar_datos_tamano_arbitrario(n):
    """Propiedad: el numero de registros generados siempre coincide
    con el numero solicitado, sin importar el valor de n."""
    df = recolectar_datos(n)
    assert len(df) == n
    assert (df["hora"].between(0, 23)).all()


@given(n=st.integers(min_value=1, max_value=100))
@settings(max_examples=10, deadline=None)
def test_ids_unicos(n):
    """Propiedad: los identificadores generados nunca se repiten."""
    df = recolectar_datos(n)
    assert df["id"].is_unique
