# -*- coding: utf-8 -*-
"""
Recursividad aplicada a GymControl (para el coloquio).

Este archivo NO modifica el TP: solo importa la lista de socios y la de
inscripciones de GymControl/src/datos.py.

Cada ejemplo copia el molde de un ejercicio visto en clase:
    1) mostrar_socios       -> cuenta regresiva / despegue.py
    2) sumar_asistencias    -> suma(n)
    3) buscar_socio         -> el ejemplo de las cajas
    4) busqueda_binaria     -> (opcional, más difícil)

Ejecutar desde la carpeta Recursividad:
    python recursividad_gymcontrol.py
"""
import os
import sys

# Permite importar los datos del TP sin tocarlos
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "GymControl", "src"))

from datos import socios, clases, inscripciones

# Recordatorio de cómo es una fila de socio en el TP:
#   ["Juan Perez", 101, 28, 1, "11-2587-8779"]
#     nombre       cod  edad tipo  teléfono
#     [0]          [1]  [2]  [3]   [4]
NOMBRE = 0
CODIGO = 1
# Fila de inscripción:  [301, 101, 205, 8, 1]  ->  la posición [3] son las asistencias
ASISTENCIAS = 3


# ==============================================================================
# 1) MOSTRAR SOCIOS  (molde: cuenta regresiva / despegue.py)
# ==============================================================================
def mostrar_socios(lista, i):
    if i == len(lista):              # CASO BASE: ya mostré todos
        print("Fin de la lista")
        return
    print(lista[i][NOMBRE])          # ACCIÓN: muestro el socio de la posición i
    mostrar_socios(lista, i + 1)     # AUTOLLAMADA con i + 1 (REDUCCIÓN)


# ==============================================================================
# 2) SUMAR ASISTENCIAS  (molde: suma(n))
# ==============================================================================
def sumar_asistencias(lista, i):
    if i == len(lista):                                      # CASO BASE: no quedan filas
        return 0
    return lista[i][ASISTENCIAS] + sumar_asistencias(lista, i + 1)   # esta fila + el resto


# ==============================================================================
# 3) BUSCAR UN SOCIO POR CÓDIGO  (molde: las cajas)
# ==============================================================================
def buscar_socio(lista, codigo, i):
    if i == len(lista):                  # CASO BASE 1: no quedan cajas -> no está
        return -1
    if lista[i][CODIGO] == codigo:       # CASO BASE 2: abrí la caja y estaba
        return i
    return buscar_socio(lista, codigo, i + 1)   # AUTOLLAMADA: sigo con la próxima caja


# ==============================================================================
# 4) (OPCIONAL) BÚSQUEDA BINARIA RECURSIVA
#    Es la versión recursiva del while de buscar_clase_binaria (src/busquedas.py)
#    La lista TIENE que estar ordenada por código.
# ==============================================================================
def busqueda_binaria(lista, codigo, inicio, fin):
    if inicio > fin:                     # CASO BASE 1: no queda nada por mirar
        return -1
    medio = (inicio + fin) // 2
    if lista[medio][0] == codigo:        # CASO BASE 2: lo encontré (en clases, [0] es el código)
        return medio
    if lista[medio][0] < codigo:         # lo que busco es más grande -> mitad derecha
        return busqueda_binaria(lista, codigo, medio + 1, fin)
    return busqueda_binaria(lista, codigo, inicio, medio - 1)   # si no -> mitad izquierda


# ==============================================================================
# DEMOSTRACIÓN
# ==============================================================================
if __name__ == "__main__":
    # Lista chiquita de 3 socios para seguir paso a paso (la misma de la guía)
    mini = socios[:3]

    print("=== 1) mostrar_socios (lista chica de 3) ===")
    mostrar_socios(mini, 0)

    print("\n=== 2) sumar_asistencias (las 3 primeras inscripciones) ===")
    print("Total:", sumar_asistencias(inscripciones[:3], 0))        # 8 + 3 + 10 = 21
    print("Total de todas las inscripciones:", sumar_asistencias(inscripciones, 0))

    print("\n=== 3) buscar_socio ===")
    print("Buscar 103 en la lista chica ->", buscar_socio(mini, 103, 0))   # 2
    print("Buscar 999 en la lista chica ->", buscar_socio(mini, 999, 0))   # -1
    pos = buscar_socio(socios, 107, 0)
    print("Buscar 107 en todos los socios ->", pos, socios[pos][NOMBRE])

    print("\n=== 4) busqueda_binaria (opcional) ===")
    ordenadas = sorted(clases, key=lambda fila: fila[0])
    for codigo in (210, 999):
        pos = busqueda_binaria(ordenadas, codigo, 0, len(ordenadas) - 1)
        print(f"Buscar clase {codigo} ->", pos, ordenadas[pos][1] if pos != -1 else "no está")
