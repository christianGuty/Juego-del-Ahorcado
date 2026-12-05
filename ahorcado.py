# Paso 1: versión inicial del ahorcado.
palabra = "python"
intentos = 6
letras = ""

while intentos > 0:
    progreso = ""
    for letra in palabra:
        if letra in letras:
            progreso += letra
        else:
            progreso += "_"
    print(progreso)
    if progreso == palabra:
        print("¡Ganaste!")
        break
    entrada = input("Ingresa una letra: ").lower()
    if len(entrada) != 1 or not entrada.isalpha():
        print("Ingresa una sola letra")
        continue
    if entrada in letras:
        print("Ya ingresaste esa letra")
        continue
    letras += entrada
    if entrada in palabra:
        print("Letra correcta")
    else:
        intentos -= 1
        print("Intentos restantes:", intentos)
if intentos == 0:
    print("Perdiste. La palabra era:", palabra)
