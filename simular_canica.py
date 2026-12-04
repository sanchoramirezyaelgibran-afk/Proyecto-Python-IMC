import random

def simular_canica(niveles=12):
    """
    Simula el recorrido de una sola canica por los niveles de obstáculos.

    Parámetros:
        niveles (int): número de niveles que recorre la canica.
            Por defecto es 12.

    Retorna:
        int: número del contenedor final donde cae la canica
            (entre 0 y niveles). Cada vez que la canica va a la
            derecha, el número aumenta en 1.
    """
    contenedor = 0
    for _ in range(niveles):
        direccion = random.choice(["izquierda", "derecha"])
        if direccion == "derecha":
            contenedor += 1
    return contenedor


# Prueba
resultado = simular_canica()
print("La canica cayó en el contenedor:", resultado)