import runpy, io, contextlib
from unittest.mock import patch
from pathlib import Path
p = Path(__file__).with_name('ahorcado.py')
def run(inputs):
    out=io.StringIO()
    with patch('random.choice',return_value=('python','Lenguaje de programación')), patch('builtins.input',side_effect=inputs), contextlib.redirect_stdout(out):
        runpy.run_path(str(p))
    return out.getvalue()
a=run(['0','1','pista','pista','12','p','p','y','t','h','o','n','no'])
assert '¡Ganaste!' in a and 'Ya utilizaste la pista.' in a and 'Ya ingresaste esa letra.' in a and 'Debes ingresar' in a and 'Intentos restantes: 8' in a and 'victorias = 1' in a
b=run(['2','pista','a','b','c','d','e','si','1','p','y','t','h','o','n','no'])
assert 'Intentos restantes: 5' in b and 'Perdiste.' in b and 'partidas = 2 | victorias = 1 | derrotas = 1' in b
c=run(['2','a','b','c','d','e','pista','f','no'])
assert 'Necesitas al menos dos intentos' in c and 'Perdiste.' in c
print('3 escenarios integrados correctos: victoria y validaciones; derrota, pista con costo y reinicio; protección del último intento.')
