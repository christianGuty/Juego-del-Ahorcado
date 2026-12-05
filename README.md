# Juego del ahorcado — Paso 1
Autónomo 2 | Lógica de Programación | UIDE

## Evidencia y análisis
La documentación oficial de Python explica que `for` recorre los elementos de una secuencia y que `break` y `continue` controlan la ejecución de bucles [1]. Un `for` con un número fijo de turnos sería menos conveniente porque las entradas inválidas no deberían consumir intentos. Un `while` permite repetir mientras queden intentos; un `for` facilita recorrer las posiciones de la palabra. Es posible utilizar solo `while`, pero aumentaría la gestión manual de índices. Se elige combinar ambas estructuras para mejorar la claridad.

Una palabra fija permite reproducir pruebas, aunque reduce la variedad. En la siguiente etapa se propone seleccionar palabras con `random.choice` [2], sin asumir que la selección evita repeticiones.

## Posición y alcance
Se propone transformar el ahorcado en un juego educativo sobre programación. La primera versión prioriza la lógica: una palabra fija, seis intentos, validación de letras y mensajes de victoria y derrota. No incluye interfaz gráfica ni mide aprendizaje.

## Conclusiones y logros
La implementación inicial conecta el diagrama con los condicionales y ciclos. Una prueba de victoria con las letras p, y, t, h, o, n se ejecutó correctamente. Se prioriza la validación de entradas y el control de intentos antes de incorporar dificultad, pistas y estadísticas.

## Diagrama
![Flujo inicial](Diagrama_Paso1.png)

## Ejecución
Con Python 3 instalado, abrir `ahorcado.py` en Visual Studio Code o ejecutar `python ahorcado.py` en una terminal. No se requieren paquetes externos.

## Fuentes
[1] Python Software Foundation. Más herramientas para control de flujo. https://docs.python.org/es/3/tutorial/controlflow.html

[2] Python Software Foundation. random — Generación de números pseudoaleatorios. https://docs.python.org/es/3/library/random.html
