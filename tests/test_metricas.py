from src.metricas import rms
from src.metricas import rms, promedio_absoluto

def test_rms():
    assert abs(rms([4, 4, 4]) - 4) < 0.001
    assert abs(rms([0, 0, 12]) - 6.9282) < 0.001

def test_promedio_absoluto():
    assert abs(promedio_absoluto([-3, 0, 6]) - 3) < 0.001