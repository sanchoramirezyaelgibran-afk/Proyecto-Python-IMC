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

def main():
    """
    Ejecuta simular_canica 3,000 veces y guarda cada resultado.

    Retorna:
        list: lista con el contenedor final de cada canica.
    """
    resultados = []
    for _ in range(3000):
        resultados.append(simular_canica())
    return resultados


resultados = main()
print("Canicas simuladas:", len(resultados))
print("Primeros 10 resultados:", resultados[:10]) 
