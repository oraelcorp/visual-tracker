from src.fisica import avanzar

def test_cinco_pasos():
    y = 0
    vy = 4
    for i in range(5):
        y, vy = avanzar(y, vy, 0.2)     # solo esto se repite

    t = 1.0                             # estas van una sola vez
    y_exacta = 4 * t - 1/2 * 9.81 * t**2

    assert abs(y - y_exacta) < 0.001