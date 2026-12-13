# Ahorcado de programación

Proyecto integrador – Lógica de Programación | UIDE | Ingeniería en Inteligencia Artificial

**Autor:** Christian Iván Gutiérrez Loor (individual)  
**Fecha:** 10 de diciembre de 2026

## Objetivo
Desarrollar una aplicación local de consola para practicar cinco conceptos básicos de programación mediante palabras ocultas, pistas y retroalimentación inmediata. No se ha medido el aprendizaje de usuarios reales.

## Funcionalidades
- Selección aleatoria de cinco términos: python, codigo, algoritmo, variable y bucle.
- Aprendizaje: 8 intentos y una pista gratuita; reto: 6 intentos y una pista que cuesta un intento (no disponible con un solo intento restante).
- Validación de entradas y letras repetidas sin penalización; revela todas las apariciones de una letra.
- Dibujo por etapas, progreso visible, victoria/derrota, definición y estadísticas de sesión.
- Reinicio de partidas sin cerrar la aplicación.

## Ejecutar
Requiere Python 3, sin librerías externas ni Internet. Desde esta carpeta:

```bash
python ahorcado.py
python pruebas.py
```
En Windows también puede usarse `py ahorcado.py` y `py pruebas.py`.

## Diseño
- [Flujo general](diagramas/Flujo_general.png)
- [Arquitectura](diagramas/Arquitectura.png)
- [Casos de uso](diagramas/Casos_de_uso.png)

`main()` coordina partidas; `solicitar_opcion()` valida menús; `jugar_partida()` aplica reglas; `mostrar_progreso()` y `dibujo()` representan el estado.

## Resultados
21/21 escenarios automatizados correctos en la versión entregada; consulta [el registro](Resultados_pruebas.txt). Las pruebas simulan entradas de consola y controlan la palabra seleccionada; no son un estudio con usuarios.

## Limitaciones
Cinco palabras, interfaz de texto, letras a-z sin tildes, estadísticas temporales; no hay medición de retención ni pruebas de accesibilidad con usuarios.

## Cronograma planificado
| Semana | Unidad | Actividad |
|---|---|---|
| 1 | Unidad 1 | Investigación de diagramas y selección del juego. |
| 2 | Unidad 1 | Requisitos, entradas/procesos/salidas y diseño de flujo y arquitectura. |
| 3 | Unidad 2 | Configuración del entorno Python y repositorio GitHub. |
| 4 | Unidad 2 | Implementación inicial y organización de funciones. |
| 5 | Unidad 3 | Integración de condicionales, ciclos y validación de datos. |
| 6 | Unidad 3 | Comentarios, niveles, pistas y pruebas de casos límite. |
| 7 | Unidad 4 | Optimización, análisis de tendencias y revisión de resultados. |
| 8 | Unidad 4 | Informe, repositorio, presentación y demostración final. |

Las actividades de semanas 5–6 se incorporan en la versión final; no se afirma una entrega previa del Autónomo 3.
