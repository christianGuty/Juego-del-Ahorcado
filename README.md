# Juego del ahorcado de programación

Autónomo 2 — Lógica de Programación

## Paso 1. Análisis y diseño

### Evidencia y comparación de alternativas
La documentación oficial de Python explica que `for` recorre los elementos de una secuencia, mientras que `break` termina el bucle que lo contiene y `continue` pasa a la siguiente iteración [1]. Para el ahorcado, un `for` resulta claro al recorrer las posiciones de una palabra, mientras que un `while` resulta adecuado para una partida cuyo número de entradas no se conoce de antemano. Usar únicamente `for` con un número fijo de turnos dificultaría no penalizar entradas repetidas o inválidas. Usar únicamente `while` también sería posible, pero exigiría gestionar manualmente los índices de la palabra.

La documentación del módulo `random` indica que `choice` selecciona un elemento de una secuencia no vacía [2]. Una palabra fija facilita las pruebas, pero reduce la variedad del juego. Una lista no vacía de palabras con pistas permite combinar variedad y propósito educativo. No se supone que la selección aleatoria garantice que nunca se repita una palabra.

### Posición y alcance
Se propone un ahorcado educativo de consola que permita practicar vocabulario de programación y, al mismo tiempo, aplicar condicionales y estructuras repetitivas. La prioridad es la claridad del algoritmo y la validación de entradas antes que la interfaz gráfica. El programa no mide directamente el aprendizaje del usuario, no guarda estadísticas entre ejecuciones y utiliza palabras sin tildes.

### Conclusiones y relación con el diagrama
El diseño inicial establece un ciclo de ingreso de letras, validación, comparación, actualización de intentos y finalización. El `while` representa la repetición de la partida, el `for` permite construir la palabra visible y los condicionales representan las decisiones del diagrama. El código actualizado agrega la selección de nivel, una pista y un resumen de resultados: estas decisiones deben incorporarse también al diagrama si se presenta la versión ampliada.

## Paso 2. Desarrollo y reflexión

### Funcionalidades
- Palabras aleatorias y pistas sobre términos de programación.
- Modo aprendizaje: ocho intentos y una pista gratuita.
- Modo reto: seis intentos y una pista que cuesta un intento (no disponible cuando solo queda uno).
- Validación de letras repetidas, números, entradas vacías y selecciones inválidas.
- Mensajes de victoria y derrota, posibilidad de volver a jugar y estadísticas de la sesión.

### Alternativas, contradicciones e integración
Una dificultad fija simplifica el programa, pero no se adapta a distintos niveles de experiencia. Las pistas gratuitas facilitan el aprendizaje, aunque pueden reducir el desafío. Una pista con costo conserva el reto, aunque puede desalentar su uso. La solución integra ambas perspectivas mediante dos modos. También combina el juego tradicional con vocabulario de programación y un resumen de desempeño.

### Evaluación técnica
Se ejecutaron tres escenarios automatizados con la palabra controlada `python` para reproducir los resultados. Estos son resultados de pruebas del código, no de un estudio con estudiantes.

| Escenario | Resultado |
|---|---|
| Victoria, selección inválida, pista gratuita, pista repetida, número y letra repetida | Correcto |
| Derrota, pista con costo, nueva partida y estadísticas de dos partidas | Correcto |
| Solicitud de pista en modo reto con un solo intento restante | Correcto |

Las pruebas permiten evaluar la lógica, pero no demuestran que el juego mejore el aprendizaje. Una futura mejora sería probar la interfaz con usuarios y recopilar observaciones reales.

## Ejecución
Con Python 3 instalado, ejecutar en la terminal:

```bash
python ahorcado.py
```

No requiere instalar bibliotecas externas.

## Fuentes
[1] Python Software Foundation. (s. f.). Más herramientas para control de flujo. https://docs.python.org/es/3/tutorial/controlflow.html

[2] Python Software Foundation. (s. f.). random — Generación de números pseudoaleatorios. https://docs.python.org/es/3/library/random.html

## Diagramas de flujo
- [Paso 1: algoritmo inicial](Diagrama_Paso1.png)
- [Paso 2: flujo general](Diagrama_Paso2_General.png)
- [Paso 2: lógica de las jugadas](Diagrama_Paso2_Jugadas.png)

## Reproducir las pruebas
Ejecutar `python pruebas.py` desde la carpeta del proyecto. Las pruebas controlan la selección aleatoria únicamente durante su ejecución. En el juego normal la palabra se elige al azar.
