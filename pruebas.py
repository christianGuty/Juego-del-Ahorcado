"""Pruebas automatizadas del ahorcado, sin dependencias externas."""
import contextlib
import io
import runpy
from pathlib import Path
from unittest.mock import patch

ARCHIVO = Path(__file__).with_name('ahorcado.py')
# Datos esperados independientes del programa: palabra y definición.
CASOS = [
    ('python', 'Lenguaje de programación'),
    ('codigo', 'Conjunto de instrucciones escritas'),
    ('algoritmo', 'Secuencia de pasos para resolver un problema'),
    ('variable', 'Espacio identificado que almacena un valor'),
    ('bucle', 'Estructura que permite repetir instrucciones'),
]


def ejecutar(entradas, palabra=CASOS[0]):
    """Ejecuta una sesión reproducible y captura sus mensajes."""
    salida = io.StringIO()
    with patch('random.choice', return_value=palabra), \
         patch('builtins.input', side_effect=entradas) as entrada, \
         contextlib.redirect_stdout(salida):
        runpy.run_path(str(ARCHIVO))
    assert entrada.call_count == len(entradas), 'Entradas no consumidas'
    return salida.getvalue()


def comprobar(texto, *esperados):
    for esperado in esperados:
        assert esperado in texto, f'No se encontró: {esperado}'


# Grupo 1: victoria, progreso y validación de entradas.
for nivel, intentos in [('1', 8), ('2', 6)]:
    for palabra in CASOS:
        letras = list(dict.fromkeys(palabra[0]))
        salida = ejecutar([nivel, *letras, 'no'], palabra)
        comprobar(salida, '¡Ganaste!', 'Palabra: ' + ' '.join(palabra[0]),
                  'partidas = 1 | victorias = 1 | derrotas = 0')
        assert salida.count(f'Intentos restantes: {intentos}\n') == len(letras) + 1

salida = ejecutar(['0', '1', 'pista', 'pista', '12', '', 'ñ', ' P ', 'p',
                   'y', 't', 'h', 'o', 'n', 'quizá', 'no'])
comprobar(salida, '¡Ganaste!', 'Ya utilizaste la pista.',
          'Ya ingresaste esa letra.', 'Debes ingresar una sola letra',
          'partidas = 1 | victorias = 1 | derrotas = 0', 'Gracias por jugar.')
assert salida.count('Intentos restantes: 8\n') == 13
assert salida.count('Debes ingresar una sola letra') == 3
print('Grupo 1: 11 escenarios correctos (victorias y validaciones).')

# Grupo 2: derrotas, pista con costo, reinicio y estadísticas.
for palabra in CASOS:
    salida = ejecutar(['2', 'pista', 'q', 'w', 'x', 'z', 'j', 'no'], palabra)
    comprobar(salida, 'Pista: ' + palabra[1], 'Intentos restantes: 5',
              'Perdiste. La palabra era: ' + palabra[0],
              'partidas = 1 | victorias = 0 | derrotas = 1')
    assert salida.count('Letra incorrecta.') == 5

salida = ejecutar(['2', 'pista', 'q', 'w', 'x', 'z', 'j', 'si', '1',
                   'p', 'y', 't', 'h', 'o', 'n', 'no'])
comprobar(salida, 'Perdiste.', '¡Ganaste!',
          'partidas = 2 | victorias = 1 | derrotas = 1')
salida = ejecutar(['1', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'i', 'no'])
comprobar(salida, 'Perdiste.', 'partidas = 1 | victorias = 0 | derrotas = 1')
assert salida.count('Letra incorrecta.') == 8
print('Grupo 2: 7 escenarios correctos (derrotas y reinicio).')

# Grupo 3: protección del último intento y pistas repetidas en reto.
salida = ejecutar(['2', 'q', 'w', 'x', 'z', 'j', 'pista', 'a', 'no'])
comprobar(salida, 'Necesitas al menos dos intentos', 'Perdiste.')
assert salida.count('Intentos restantes: 1\n') == 2
salida = ejecutar(['2', 'pista', 'pista', 'p', 'y', 't', 'h', 'o', 'n', 'no'])
comprobar(salida, 'Ya utilizaste la pista.', '¡Ganaste!')
assert salida.count('Intentos restantes: 5\n') == 8
print('Grupo 3: 2 escenarios correctos (reglas de pistas).')
print('Resultado: 20 de 20 escenarios correctos en 3 grupos.')
