# Juego del ahorcado de programación

Autónomo 2 — Lógica de Programación

## Paso 1. Análisis y diseño

### Evidencia y comparación de alternativas
La documentación oficial de Python explica que `for` recorre los elementos de una secuencia, mientras que `break` termina el bucle que lo contiene y `continue` pasa a la siguiente iteración [1]. Para el ahorcado, un `for` resulta claro al recorrer las posiciones de una palabra, mientras que un `while` resulta adecuado para una partida cuyo número de entradas no se conoce de antemano. Usar únicamente `for` con un número fijo de turnos dificultaría no penalizar entradas repetidas o inválidas. Usar únicamente `while` también sería posible, pero exigiría gestionar manualmente los índices de la palabra.

La documentación del módulo `random` indica que `choice` selecciona un elemento de una secuencia no vacía [2]. Una palabra fija facilita las pruebas, pero reduce la variedad del juego. Una lista no vacía de palabras con pistas permite combinar variedad y propósito educativo. No se supone que la selección aleatoria garantice que nunca se repita una palabra.

### Valoración crítica de las fuentes
Las referencias [1] y [2] describen el comportamiento de Python, pero no establecen qué diseño de juego es más educativo. Por ello se compararon alternativas con criterios propios: claridad del flujo, control preciso de errores y variedad. Una selección aleatoria independiente es sencilla, pero puede repetir términos; una lista mezclada sin reposición evitaría repeticiones dentro de un ciclo, a costa de gestionar el estado de la lista. Para este alcance se priorizó la implementación sencilla. La selección al azar no se interpreta como evidencia de aprendizaje.

### Posición y alcance
Se propone un ahorcado educativo de consola que permita practicar vocabulario de programación y, al mismo tiempo, aplicar condicionales y estructuras repetitivas. La prioridad es la claridad del algoritmo y la validación de entradas antes que la interfaz gráfica. El programa no mide directamente el aprendizaje del usuario, no guarda estadísticas entre ejecuciones y utiliza palabras sin tildes.

### Conclusiones y relación con el diagrama
El diseño inicial establece un ciclo de ingreso de letras, validación, comparación, actualización de intentos y finalización. El `while` representa la repetición de la partida, el `for` permite construir la palabra visible y los condicionales representan las decisiones del diagrama. El código actualizado agrega la selección de nivel, una pista y un resumen de resultados: estas decisiones aparecen en los dos diagramas del Paso 2. Las pruebas de la versión inicial confirmaron victoria, derrota y validación de entradas (3 de 3 escenarios).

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
Se ejecutaron 20 escenarios automatizados, organizados en tres grupos. Las pruebas controlan la palabra elegida para que los resultados sean reproducibles. Se comprobó cada una de las cinco palabras en ambos niveles, incluyendo términos con letras repetidas. Estos son resultados del código, no de un estudio con estudiantes.

| Grupo | Criterios comprobados | Resultado |
|---|---|---:|
| 1. Victoria y validaciones | Cinco palabras en dos niveles; progreso completo, intentos conservados, nivel y respuesta de reinicio inválidos, entradas vacías, números, ñ, mayúsculas, espacios, letras y pistas repetidas | 11/11 |
| 2. Derrota y reinicio | Derrota en reto con cada palabra, costo de pista, derrota en aprendizaje, reinicio y estadísticas acumuladas | 7/7 |
| 3. Reglas de pistas | Protección del último intento y rechazo de segunda pista en reto sin costo adicional | 2/2 |
| **Total** | | **20/20** |

Los resultados se pueden reproducir ejecutando `python pruebas.py`. Las pruebas también comprueban que se consumen las entradas previstas y que aparecen los resultados esperados. No cubren toda situación posible ni evalúan la distribución estadística de la selección aleatoria.

### Reflexión, síntesis e innovación
El diseño integra el reto del ahorcado con definiciones de programación, reglas de ayuda diferenciadas y un resumen de desempeño. La diferencia entre los niveles no se limita al número de intentos: también cambia el costo de la ayuda. El estudiante puede usar el modo aprendizaje para familiarizarse con términos y el modo reto para practicar su recuperación con menos ayuda. Es una adaptación educativa, no una afirmación de que el juego sea inédito o de que su eficacia pedagógica esté demostrada.

El criterio prioritario fue la corrección de la lógica: no penalizar entradas inválidas ni repetidas, descontar exactamente un intento cuando corresponde y mantener coherentes los resultados de la sesión. Las pruebas respaldan esos criterios. En segundo lugar se priorizó la facilidad de uso con pistas y mensajes de error. Como consecuencia, el programa distingue errores de entrada de errores de conocimiento, pero no permite medir cuánto aprendió el usuario.

Una pregunta para una futura evaluación sería: ¿la ayuda gratuita mejora la capacidad de recordar un término en una segunda partida sin pista frente al modo reto? Para comprobarlo se necesitaría una prueba con usuarios, una medición previa y posterior y condiciones comparables. No se ha realizado ese estudio.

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
