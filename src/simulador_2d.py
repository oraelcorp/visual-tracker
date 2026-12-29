import random
random.seed(1)

x = 0 #Starting position
y = 0 #Starting position
vx = float(input("What is the vx value in m/s? ")) #Velocity in x direction in m/s
vy = float(input("What is the vy value in m/s? ")) #Velocity in y direction in m/s
dt = 0.2 #Time interval in seconds
t = 0 #Starting time

def subida_bajada():
    if abs(vy) < 0.1:
        print("El objeto esta en el punto mas alto.")
    elif vy > 0:
        print("El objeto esta subiendo.")
    elif vy < 0:
        print("El objeto esta bajando.")


rapidez_salida = (vx**2 + vy**2) ** 0.5
print(f"Rapidez de salida: {rapidez_salida:.2f} m/s")

x_camara = 0
y_camara = 0
velocidades = []

errores_y = []
errores_x_sin = []
errores_x_con =[]
velocidades_y = []

vy0 = vy

xs = [0]
ys = [0]
xs_cam = []
ys_cam = []




for i in range(10):
    x_anterior = x          # guarda dónde estaba
    y_anterior = y

    x = x + vx * dt
    y = y + vy * dt - 0.5 * 9.81 * dt**2
    vy = vy - 9.81 * dt
    t = t + dt
    y_exacta = vy0 * t - 1/2 * 9.81 * t**2

    if i > 0:
        error_y = abs(y - y_prediccion)
        errores_y.append(error_y)
        print(f"fallo en y: {error_y *100:.0f} cm")
        errores_x_sin.append(abs(x - x_pred_sin))
        errores_x_con.append(abs(x - x_prediccion))


    print(f"t = {t:.2f} s   x = {x:.2f} m   y = {y:.2f} m")

    vx_medida = (x - x_anterior) / dt     # (nueva - anterior) / dt
    vy_medida = (y - y_anterior) / dt

    y_camara_anterior = y_camara
    y_camara = y + random.uniform(-0.05, 0.05)
    vy_camara = (y_camara - y_camara_anterior) / dt
    velocidades_y.append(vy_camara)
    ultimas_y = velocidades_y[-3:]

    corregidas = []
    for j in range(len(ultimas_y)):
        pasos_atras = len(ultimas_y) - 1 - j
        corregidas.append(ultimas_y[j] -9.81 *dt * pasos_atras)

    vy_filtrada = sum(corregidas) / len(corregidas)
    vy_siguiente = vy_filtrada - 9.81 *dt
    

    x_camara_anterior = x_camara
    x_camara = x + random.uniform(-0.05, 0.05)
    vx_camara = (x_camara - x_camara_anterior) / dt
    velocidades.append(vx_camara)
    ultimas = velocidades[-3:]
    promedio_movil = sum(ultimas) / len(ultimas)

    xs.append(x)
    ys.append(y)
    xs_cam.append(x_camara)
    ys_cam.append(y_camara)


    x_prediccion = x_camara + promedio_movil *dt
    x_pred_sin = x_camara + vx_camara *dt
    y_prediccion = y_camara + vy_siguiente *dt
    print(f" prediccion para la siguiente vuelta: x = {x_prediccion:.2f} m")
    print(f" prediccion para la siguiente vuelta: y = {y_prediccion:.2f} m")
    print(f" vx filtrada = {promedio_movil:.2f} m/s")
    print(f" camara: x =  {x_camara:.2f} m vx = {vx_camara:.2f} m/s")
    print(f"   vx medida = {vx_medida:.2f} m/s   vy medida = {vy_medida:.2f} m/s")

    if y < 0:
        print("El objeto ha tocado el suelo.")
        break
    subida_bajada()

#Fallo promedio en la prediccion en y (cm)
print(f"Fallo promedio en y: {sum(errores_y) / len(errores_y) * 100:.1f} cm")

print(f"Fallo en x SIN filtro: {sum(errores_x_sin) / len(errores_x_sin) * 100:.1f} cm")
print(f"Fallo en x CON filtro: {sum(errores_x_con) / len(errores_x_con) * 100:.1f} cm")

promedio_velocidades = sum(velocidades) / len(velocidades)
print(f"Velocity avg:  {promedio_velocidades:.2f}")

rapidez = (vx**2 + vy**2)**0.5 #Calculating speed using Pythagorean theorem
print(f"Rapidez final = {rapidez:.2f} m/s")

print(f"y simulada = {y:.2f} m   y exacta = {y_exacta:.2f} m")

import matplotlib.pyplot as plt
ts = [k * t / 100 for k in range(101)]
x_curve = [vx * s for s in ts]
y_curve = [vy0 * s - 0.5 * 9.81 * s**2 for s in ts]


plt.plot(x_curve, y_curve, label="exacta")    # línea
plt.plot(xs, ys, "o", label="simulada")       # puntos
plt.plot(xs_cam, ys_cam, "x", label="camara") # cruces
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.legend()
plt.grid(True)
plt.show()


