def avanzar(y ,vy, dt):
    y_nueva = y + vy  * dt - 0.5 * 9.81 *dt**2
    vy_nueva = vy - 9.81 * dt
    return y_nueva, vy_nueva

y1, vy1 = avanzar(0, 4, 0.2)
print(f"y = {y1:.2f} vy = {vy1:.2f}")