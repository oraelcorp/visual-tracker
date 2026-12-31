# Mezcla la predicción (física) con la medición de la cámara.
# K (de 0 a 1) = cuánto le creo a la cámara:
#   K = 0 -> solo la predicción
#   K = 1 -> solo la cámara
# Parte de la predicción y avanza una fracción K hacia la cámara.

def mezclar(prediccion, camara, K):
    diferencia = camara - prediccion
    avance = diferencia * K
    return prediccion + avance

#Es mejor incrementar K o descrecerla?

def calcular_K(error_pred, error_cam):
    var_pred = error_pred ** 2
    var_cam = error_cam ** 2
    return var_pred / (var_cam + var_pred)

def paso_filtro(x_camara, x_prediccion_k, v_est, duda, Q, var_cam, dt, a=0):
    var_pred = duda + Q
    K = var_pred / (var_pred + var_cam)
    duda = (1 - K) * var_pred
    sorpresa = x_camara - x_prediccion_k
    if abs(sorpresa) > 0.20:
        K_v = 1
        K = 1
    else:
        K_v = 0.2
    x_estimada = mezclar(x_prediccion_k, x_camara, K)
    v_est = v_est + K_v * sorpresa / dt
    
    x_prediccion_k = x_estimada + v_est * dt + 0.5 * a * dt**2
    v_est = v_est + a * dt

    return x_estimada, x_prediccion_k, v_est, duda