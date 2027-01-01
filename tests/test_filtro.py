import pytest

from src.filtro import mezclar
from src.filtro import calcular_K
from src.filtro import paso_filtro

def test_mezclar():
    assert abs(mezclar(1.20, 1.30, 0.8) - 1.28) < 0.001
    assert abs(mezclar(1.20, 1.30, 0) - 1.20 ) < 0.001
    assert abs(mezclar(1.20, 1.30, 1) - 1.30) < 0.001

def test_calcular_k():
    assert abs(calcular_K(3, 3) - 0.5) < 0.001
    assert abs(calcular_K(4, 2) - 0.8) < 0.001
    assert abs(calcular_K(2, 4) - 0.2) < 0.001

def test_paso_filtro():
    x_est, x_pred, v, duda = paso_filtro(1.83, 1.80, 3.0, 0.0025, 0.005, 0.0025, 0.2)

    assert x_est == pytest.approx(1.8225)
    assert x_pred == pytest.approx(2.4285)
    assert v == pytest.approx(3.03)
    assert duda == pytest.approx(0.001875)

def test_paso_filtro_gravedad():
    x_est, x_pred, v, duda = paso_filtro(0, 0, 4, 0.0025, 0.005, 0.0025, 0.2, a=-9.81)

    assert x_est == pytest.approx(0)
    assert x_pred == pytest.approx(0.6038)
    assert v == pytest.approx(2.038)

def test_paso_filtro_giro():
    x_est, x_pred, v, duda = paso_filtro(1.20, 2.40, 3.0, 0.0025, 0.005, 0.0025, 0.2)

    assert x_est == pytest.approx(1.20)
    assert x_pred == pytest.approx(0.60)
    assert v == pytest.approx(-3.0)