# Proyecto 3: Simulación de la Máquina de Galton

**Autor:** Yael Sánchez
**Curso:** Fundamentos de Python (UCamp)

## Descripción
Este programa simula una máquina de Galton: una canica cae por 12 niveles
de obstáculos y en cada nivel se va a la izquierda o a la derecha al azar.

## Lógica de la máquina de Galton
1. La canica empieza en el contenedor 0.
2. En cada nivel se elige "izquierda" o "derecha" con `random.choice`.
3. Si va a la derecha, el contenedor aumenta en 1.
4. Al final cae en un contenedor entre 0 y 12.
5. Se repite con 3,000 canicas y los resultados se guardan en una lista.
6. Con la lista se dibuja un histograma.

Se forma una campana: la mayoría cae en el centro (6 y 7) y pocas en las
orillas, porque hay más caminos posibles para llegar al centro.

## Estructura del código
- `simular_canica(niveles=12)`: simula una canica y regresa su contenedor.
- `main()`: simula 3,000 canicas y regresa la lista de resultados.
- `graficar_resultados(datos)`: genera el histograma.

## Cómo ejecutarlo
1. `pip install matplotlib`
2. `python YAEL_SANCHEZ_proyectoM3.py`

## Reflexión sobre el uso de funciones y módulos
Este proyecto fue algo difícil para mí. Cometí varios errores en el camino,
pero entre más me equivocaba, más fácil me era encontrar las fallas y
entender por qué el código no funcionaba. Así fui aprendiendo a leer los
errores y a corregirlos.

Usar funciones me ayudó a dividir el programa en partes: una simula una
canica, otra repite el proceso 3,000 veces y otra hace la gráfica. Así pude
reutilizar `simular_canica` sin copiar el mismo código muchas veces. Los
módulos `random` y `matplotlib` me dieron herramientas ya hechas para el
azar y para dibujar el histograma, y no tuve que programar todo desde cero.