import random

# Cada palabra tiene una pista relacionada con la programación.
palabras = [
    ("python", "Lenguaje de programación"),
    ("codigo", "Conjunto de instrucciones escritas"),
    ("algoritmo", "Secuencia de pasos para resolver un problema"),
    ("variable", "Espacio identificado que almacena un valor"),
    ("bucle", "Estructura que permite repetir instrucciones")
]

jugadas = 0
victorias = 0
jugar = "si"
print("=== AHORCADO DE PROGRAMACIÓN ===")

# Bucle exterior: permite iniciar nuevas partidas.
while jugar == "si":
    nivel = input("Nivel: 1. Aprendizaje (8 intentos) / 2. Reto (6 intentos): ").strip()
    while nivel not in ("1", "2"):
        nivel = input("Selecciona 1 o 2: ").strip()

    if nivel == "1":
        intentos = 8
    else:
        intentos = 6

    palabra, pista = random.choice(palabras)
    letras = ""
    pista_usada = False
    gano = False
    jugadas += 1

    # Bucle interior: controla los intentos de una partida.
    while intentos > 0:
        progreso = ""
        # Recorre todas las posiciones, incluidas letras repetidas.
        for letra in palabra:
            if letra in letras:
                progreso += letra
            else:
                progreso += "_"

        print("\nPalabra:", " ".join(progreso))
        print("Intentos restantes:", intentos)
        print("Letras utilizadas:", letras or "Ninguna")

        if progreso == palabra:
            gano = True
            victorias += 1
            print("¡Ganaste! Adivinaste la palabra.")
            break

        entrada = input("Ingresa una letra o escribe pista: ").strip().lower()

        # Una pista gratuita en aprendizaje; en reto cuesta un intento.
        if entrada == "pista":
            if pista_usada:
                print("Ya utilizaste la pista.")
            elif nivel == "2" and intentos == 1:
                print("Necesitas al menos dos intentos para pedir una pista en reto.")
            else:
                pista_usada = True
                print("Pista:", pista)
                if nivel == "2":
                    intentos -= 1
            continue

        # Las entradas inválidas o repetidas no se penalizan.
        if len(entrada) != 1 or entrada not in "abcdefghijklmnopqrstuvwxyz":
            print("Debes ingresar una sola letra de a a z.")
            continue
        if entrada in letras:
            print("Ya ingresaste esa letra.")
            continue

        letras += entrada
        if entrada in palabra:
            print("¡Letra correcta!")
        else:
            intentos -= 1
            print("Letra incorrecta.")

    if not gano:
        print("Perdiste. La palabra era:", palabra)
        print("Concepto:", pista)

    print("Estadísticas: partidas =", jugadas, "| victorias =", victorias,
          "| derrotas =", jugadas - victorias)
    jugar = input("¿Volver a jugar? (si/no): ").strip().lower()
    while jugar not in ("si", "no"):
        jugar = input("Escribe si o no: ").strip().lower()

print("Gracias por jugar.")
