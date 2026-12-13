"""Pruebas reproducibles de la versión integradora; ejecutar python pruebas.py."""
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
import ahorcado


def ejecutar(entradas, palabra=ahorcado.PALABRAS[0]):
    salida = StringIO()
    with patch('ahorcado.random.choice', return_value=palabra), patch('builtins.input', side_effect=entradas) as entrada, redirect_stdout(salida):
        ahorcado.main()
    assert entrada.call_count == len(entradas)
    return salida.getvalue()


def comprobar(salida, *mensajes):
    for mensaje in mensajes:
        assert mensaje in salida, mensaje


def main():
    total = 0
    for nivel, intentos in [('1', 8), ('2', 6)]:
        for palabra in ahorcado.PALABRAS:
            letras = list(dict.fromkeys(palabra[0]))
            s = ejecutar([nivel, *letras, 'no'], palabra)
            comprobar(s, '¡Ganaste!', 'Palabra: ' + ' '.join(palabra[0]), 'partidas = 1 | victorias = 1 | derrotas = 0')
            assert s.count(f'Intentos restantes: {intentos}\n') == len(letras) + 1
            total += 1
            print(f'OK {total:02}: victoria {palabra[0]}, nivel {nivel}')
    s = ejecutar(['0','1','pista','pista','12','','ñ',' P ','p','y','t','h','o','n','quizá','no'])
    comprobar(s,'¡Ganaste!','Ya utilizaste la pista.','Ya ingresaste esa letra.','Opción no válida.')
    assert s.count('Intentos restantes: 8\n') == 13
    assert s.count('Debes ingresar una sola letra') == 3
    total += 1; print(f'OK {total:02}: validaciones y pista gratuita')
    for palabra in ahorcado.PALABRAS:
        s = ejecutar(['2','pista','q','w','x','z','j','no'], palabra)
        comprobar(s,'Pista: '+palabra[1],'Intentos restantes: 5','Perdiste. La palabra era: '+palabra[0], 'partidas = 1 | victorias = 0 | derrotas = 1')
        assert s.count('Letra incorrecta.') == 5
        total += 1; print(f'OK {total:02}: derrota reto {palabra[0]}')
    s = ejecutar(['2','pista','q','w','x','z','j','si','1','p','y','t','h','o','n','no'])
    comprobar(s,'Perdiste.','¡Ganaste!','partidas = 2 | victorias = 1 | derrotas = 1')
    total += 1; print(f'OK {total:02}: reinicio y estadísticas')
    s = ejecutar(['1','a','b','c','d','e','f','g','i','no'])
    comprobar(s,'Perdiste.','partidas = 1 | victorias = 0 | derrotas = 1')
    assert s.count('Letra incorrecta.') == 8
    total += 1; print(f'OK {total:02}: derrota aprendizaje')
    s = ejecutar(['2','q','w','x','z','j','pista','a','no'])
    comprobar(s,'Necesitas al menos dos intentos','Perdiste.')
    assert s.count('Intentos restantes: 1\n') == 2
    total += 1; print(f'OK {total:02}: protección del último intento')
    s = ejecutar(['2','pista','pista','p','y','t','h','o','n','no'])
    comprobar(s,'Ya utilizaste la pista.','¡Ganaste!')
    assert s.count('Intentos restantes: 5\n') == 8
    total += 1; print(f'OK {total:02}: segunda pista sin costo')
    assert ahorcado.mostrar_progreso('algoritmo','o') == '___o____o'
    total += 1; print(f'OK {total:02}: función de progreso aislada')
    print(f'Resultado: {total}/{total} escenarios correctos.')


if __name__ == '__main__':
    main()
