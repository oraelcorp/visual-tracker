import random
from filtro import paso_filtro
from metricas import rms

def correr(semilla, giro=True):
    random.seed(semilla)                       # hueco 1
    x = 0
    vx = 3
    dt = 0.2
    var_cam = 0.05**2
    duda = var_cam
    errores = []

    for i in range(5):
        if i == 3 and giro:
            vx = -3                           # el giro
        x = x + vx * dt
        if i > 0:
            errores.append(abs(x - x_pred))

        random.uniform(-0.05, 0.05)           # el dado del ruido de Y
        x_camara = x + random.uniform(-0.05, 0.05)

        if i == 0:
            v_est = x_camara / dt
            x_pred = x_camara + v_est * dt
        else:
            x_est, x_pred, v_est, duda =  paso_filtro(x_camara, x_pred, v_est, duda, 0.005, var_cam, dt)  # hueco 2 (Q = 0.005)

    return rms(errores) * 100

def correr_sin_filtro(semilla, giro=True):
    random.seed(semilla)
    x = 0
    vx = 3
    dt = 0.2
    x_anterior = 0
    errores = []

    for i in range(5):
        if i == 3 and giro:
            vx = -3
        x = x + vx * dt
        if i > 0:
            errores.append(abs(x - x_pred))

        random.uniform(-0.05, 0.05)
        x_camara = x + random.uniform(-0.05, 0.05)

        v = (x_camara - x_anterior) / dt          # velocidad con las dos fotos
        x_pred = x_camara + v * dt    # dónde estará después de dt
        x_anterior = x_camara

    return rms(errores) * 100

def correr_promedio_movil(semilla, giro=True):
    random.seed(semilla)
    x = 0
    vx = 3
    dt = 0.2
    x_anterior = 0
    errores = []
    velocidades = []

    for i in range(5):
        if i == 3 and giro:
            vx = -3
        x = x + vx * dt
        if i > 0:
            errores.append(abs(x - x_pred))

        random.uniform(-0.05, 0.05)
        x_camara = x + random.uniform(-0.05, 0.05)

        v = (x_camara - x_anterior) / dt          # velocidad con las dos fotos
        velocidades.append(v)
        ultimas = velocidades[-3:]
        v_prom = sum(ultimas) / len(ultimas)      # promedio de las últimas 3
        x_pred = x_camara + v_prom * dt
        x_anterior = x_camara

    return rms(errores) * 100


resultados = []

for s in range(1000):
    resultados.append(correr(s))

promedio = sum(resultados) / len(resultados)
print(f"promedio con giro: {promedio:.1f} cm")

resultados_sin = []

for s in range(1000):
    resultados_sin.append(correr(s, giro=False))        # sin giro

promedio_sin = sum(resultados_sin) / len(resultados_sin)
print(f"promedio sin giro: {promedio_sin:.1f} cm")

crudo = []
crudo_sin = []

for s in range(1000):
    crudo.append(correr_sin_filtro(s))
    crudo_sin.append(correr_sin_filtro(s, giro=False))

print(f"sin filtro, con giro: {sum(crudo) / len(crudo):.1f} cm")
print(f"sin filtro, sin giro: {sum(crudo_sin) / len(crudo_sin):.1f} cm")

movil = []
movil_sin = []

for s in range(1000):
    movil.append(correr_promedio_movil(s))
    movil_sin.append(correr_promedio_movil(s, giro=False))

print(f"promedio móvil, con giro: {sum(movil) / len(movil):.1f} cm")
print(f"promedio móvil, sin giro: {sum(movil_sin) / len(movil_sin):.1f} cm")
