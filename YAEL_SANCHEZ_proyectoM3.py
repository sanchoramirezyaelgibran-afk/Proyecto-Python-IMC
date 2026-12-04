# Proyecto 3: Simulación de la máquina de Galton
# Autor: Yael Sánchez

import random                    # Para decidir izquierda o derecha al azar
import matplotlib.pyplot as plt  # Para dibujar el histograma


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
    # La canica empieza en el contenedor 0
    contenedor = 0

    # En cada nivel la canica elige izquierda o derecha al azar
    for _ in range(niveles):
        direccion = random.choice(["izquierda", "derecha"])
        # Solo si va a la derecha se mueve de contenedor
        if direccion == "derecha":
            contenedor += 1

    # Regresa el contenedor donde terminó la canica
    return contenedor


def main():
    """
    Ejecuta simular_canica 3,000 veces y guarda cada resultado.

    Retorna:
        list: lista con el contenedor final de cada canica.
    """
    # Lista donde se guarda el resultado de cada canica
    resultados = []

    # Se simulan 3,000 canicas, una por vuelta
    for _ in range(3000):
        resultados.append(simular_canica())

    return resultados


def graficar_resultados(datos):
    """
    Genera un histograma con los resultados de la simulacion.

    Parámetros:
        datos (list): lista con el contenedor final de cada canica.

    Retorna:
        None: solo muestra el gráfico en pantalla.
    """
    # Una barra por cada contenedor, del 0 al 12
    plt.hist(datos, bins=range(14), edgecolor="black")

    # Título y nombres de los ejes
    plt.title("Máquina de Galton: 3,000 canicas")
    plt.xlabel("Distribución de canicas")
    plt.ylabel("Cantidad de canicas")

    # Muestra la ventana con la gráfica
    plt.show()

# Programa principal: simula y luego grafica
resultados = main()
graficar_resultados(resultados)