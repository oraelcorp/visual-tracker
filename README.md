# Visual Tracker · Sísifo by Aureon

Proyecto personal de Javier Trapero (Ingeniería Mecatrónica): una plataforma civil y educativa que detecta, sigue y predice el movimiento de un objeto, y orienta una cámara hacia él. La meta final es seguir un dron pequeño con una luz.

**Estado:** etapa 2 (estimación y predicción) terminada en simulación. Todavía no hay cámara ni hardware.

## Qué hace hoy

- Simula un tiro parabólico en 2D, con un giro brusco en x y ruido de cámara de ±5 cm.
- Junta lo que ve la cámara con una predicción física, usando un filtro de Kalman sencillo en x y en y (en y incluye la gravedad).
- Predice dónde estará el objeto 0.2 s después y mide cuánto falló.
- Si la sorpresa (cámara − predicción) pasa de 20 cm, le cree por completo a la cámara y corrige la velocidad.

![Trayectoria con predicciones del filtro](docs/trayectoria.png)

## Resultados

Error RMS al predecir x, promediado sobre 1000 semillas de ruido (vx = 3 m/s, dt = 0.2 s, 5 pasos). En la prueba con giro, la velocidad cambia de 3 a −3 m/s.

| Método | Sin giro | Con giro |
|---|---|---|
| Filtro de Kalman | **3.9 cm** | 60.2 cm |
| Promedio móvil (3 mediciones) | 4.4 cm | 72.2 cm |
| Sin filtro | 6.0 cm | 60.3 cm |

Sin giro, el filtro tiene 35% menos error que no filtrar. Con giro, prácticamente empata con no filtrar: ninguno puede adivinar el giro antes de verlo.

## Limitaciones

- El umbral de 20 cm, el valor de Q y la ganancia de velocidad se eligieron a mano; el modelo corrige su estimación, pero no aprende.
- Un cambio brusco de velocidad se recupera rápido, pero uno pequeño o una aceleración gradual se siguen mal.
- Es una simulación simplificada, no el desempeño de un equipo real.

## Qué aprendí

- El filtro junta lo que ve la cámara con una predicción basada en física y matemáticas, y corrige su rumbo según el comportamiento del objeto.
- Cuando el objeto gira, detecta el giro y recalcula su movimiento para seguirlo.
- Lo más difícil fue mezclar física con programación: nunca lo había hecho a ese nivel.

## Cómo correrlo

```
py -m pip install -r requirements.txt pytest
py src/simulador_2d.py     # pide vx y vy (ejemplo: 3 y 4)
py src/comparar.py         # tabla de 1000 semillas
py -m pytest               # pruebas contra cálculos a mano
```

## Siguiente

Etapa 3, visión: detectar el objeto con la cámara de la laptop.

Desarrollado con la mentoría de Claude (IA).
