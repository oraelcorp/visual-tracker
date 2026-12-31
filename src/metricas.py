def rms(errores):
    cuadrados = []
    for e in errores:
        cuadrados.append(e ** 2)
    promedio = sum(cuadrados) / len(cuadrados)
    return promedio ** 0.5

def promedio_absoluto(errores):
    lista = []  #crear lista nueva
    for i in errores:
        lista.append(abs(i))
    return sum(lista) / len(lista)


