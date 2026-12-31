# Visual Tracker

Proyecto personal de Javier Trapero (Ingeniería Mecatrónica): una plataforma civil y educativa que detecte, siga y prediga el movimiento de un objeto y oriente una cámara hacia él.

**Estado:** etapa 1, simulación. Todavía no hay cámara ni hardware.

## Qué hace hoy

`src/simulador_2d.py` simula un tiro parabólico en 2D y:

- agrega ruido de cámara de ±5 cm a la posición;
- estima la velocidad y la filtra con las últimas 3 mediciones (en y, corrigiendo la gravedad);
- predice la siguiente posición y mide cuánto falló;
- grafica la trayectoria exacta, la simulada y la medida.

![Trayectoria](docs/trayectoria.png)

## Resultado actual

Con vx = 3 m/s, vy = 4 m/s, dt = 0.2 s y una sola semilla (1), el fallo promedio al predecir en x fue de 5.8 cm sin filtro y 3.5 cm con filtro. Es una simulación simplificada, no el desempeño de un equipo real.

## Cómo correrlo

```
py -m pip install -r requirements.txt
py src/simulador_2d.py
```

## Siguiente

Primera prueba automática contra la solución exacta.

Desarrollado con la mentoría de Claude (IA).
