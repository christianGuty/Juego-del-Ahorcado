"""Ahorcado educativo de programación, versión integradora."""
import random

PALABRAS = [
    ('python', 'Lenguaje de programación'),
    ('codigo', 'Conjunto de instrucciones escritas'),
    ('algoritmo', 'Secuencia de pasos para resolver un problema'),
    ('variable', 'Espacio identificado que almacena un valor'),
    ('bucle', 'Estructura que permite repetir instrucciones'),
]


def solicitar_opcion(mensaje, opciones):
    """Repite la pregunta hasta recibir una opción válida."""
    while True:
        opcion = input(mensaje).strip().lower()
        if opcion in opciones:
            return opcion
        print('Opción no válida. Intenta nuevamente.')


def mostrar_progreso(palabra, letras):
    """Recorre la palabra y revela todas las letras acertadas."""
    progreso = ''
    for letra in palabra:
        if letra in letras:
            progreso += letra
        else:
            progreso += '_'
    return progreso


DIBUJOS = (
    ' +---+\n |   |\n     |\n     |\n     |\n     |\n=======',
    ' +---+\n |   |\n O   |\n     |\n     |\n     |\n=======',
    ' +---+\n |   |\n O   |\n |   |\n     |\n     |\n=======',
    ' +---+\n |   |\n O   |\n/|   |\n     |\n     |\n=======',
    ' +---+\n |   |\n O   |\n/|\\  |\n     |\n     |\n=======',
    ' +---+\n |   |\n O   |\n/|\\  |\n/    |\n     |\n=======',
    ' +---+\n |   |\n O   |\n/|\\  |\n/ \\  |\n     |\n=======',
)


def dibujo(intentos, maximo):
    """Escala el dibujo a seis etapas para los dos niveles."""
    return DIBUJOS[(maximo - intentos) * 6 // maximo]


def jugar_partida(nivel, palabra, pista):
    """Controla una partida; devuelve True si el jugador gana."""
    maximo = 8 if nivel == '1' else 6
    intentos = maximo
    letras = ''
    pista_usada = False
    while intentos > 0:
        progreso = mostrar_progreso(palabra, letras)
        print('\nPalabra:', ' '.join(progreso))
        print('Intentos restantes:', intentos)
        print(dibujo(intentos, maximo))
        print('Letras utilizadas:', letras or 'Ninguna')
        if progreso == palabra:
            print('¡Ganaste! Adivinaste la palabra.')
            return True
        entrada = input('Ingresa una letra o escribe pista: ').strip().lower()
        # La pista cuesta un intento solamente en modo reto.
        if entrada == 'pista':
            if pista_usada:
                print('Ya utilizaste la pista.')
            elif nivel == '2' and intentos == 1:
                print('Necesitas al menos dos intentos para pedir una pista en reto.')
            else:
                pista_usada = True
                print('Pista:', pista)
                if nivel == '2':
                    intentos -= 1
            continue
        # Entradas inválidas y repetidas no consumen intentos.
        if len(entrada) != 1 or entrada not in 'abcdefghijklmnopqrstuvwxyz':
            print('Debes ingresar una sola letra de a a z.')
            continue
        if entrada in letras:
            print('Ya ingresaste esa letra.')
            continue
        letras += entrada
        if entrada in palabra:
            print('¡Letra correcta!')
        else:
            intentos -= 1
            print('Letra incorrecta.')
    print(dibujo(0, maximo))
    print('Perdiste. La palabra era:', palabra)
    return False


def main():
    """Coordina partidas y estadísticas de una sesión local."""
    partidas = victorias = 0
    print('=== AHORCADO DE PROGRAMACIÓN ===')
    while True:
        nivel = solicitar_opcion('Nivel: 1. Aprendizaje (8 intentos) / 2. Reto (6 intentos): ', ('1', '2'))
        palabra, pista = random.choice(PALABRAS)
        partidas += 1
        if jugar_partida(nivel, palabra, pista):
            victorias += 1
        print('Concepto:', pista)
        print('Estadísticas: partidas =', partidas, '| victorias =', victorias, '| derrotas =', partidas - victorias)
        if solicitar_opcion('¿Volver a jugar? (si/no): ', ('si', 'no')) == 'no':
            break
    print('Gracias por jugar.')


if __name__ == '__main__':
    main()
