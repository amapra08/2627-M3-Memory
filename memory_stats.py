"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple, Optional

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""
    res = []
    with open(ruta, encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)  
        for linea in lector:
                id_partida=linea[0].strip()
                jugador=linea[1].strip()
                fecha=parsea_fecha(linea[2])
                tablero=parsea_tablero(linea[3],linea[4])
                movimientos=int(linea[5])
                parejas=int(linea[6])
                segundos=int(linea[7])
                dificultad=linea[8].strip()
                partida = Partida(id_partida, jugador, fecha, tablero, movimientos, parejas, segundos, dificultad)
                res.append(partida)  
        return res 
def parsea_fecha(fecha_str: str) -> datetime:
    return datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")

def parsea_tablero(filas_str: str, columnas_str: str) -> Tablero:
   filas = int(filas_str.strip())
   columnas = int(columnas_str.strip())
   tablero = Tablero(filas, columnas)
   return tablero
  


def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    candidatas = []
    for p in partidas:
        if not esta_terminada(p):
            continue
        if dificultad is not None and p.dificultad != dificultad:
            continue
        candidatas.append(p)
    ordenadas = sorted(candidatas, key=lambda p: (p.movimientos, p.segundos, p.fecha))

    top = []
    for p in ordenadas[:n]:
        top.append((p.jugador, p.movimientos, p.segundos))
    return top

    
def esta_terminada(partida: Partida) -> bool:
    # Una partida está terminada si ha encontrado todas las parejas posibles del tablero
    total_parejas = partida.tablero.filas * partida.tablero.columnas // 2
    return partida.parejas == total_parejas
    raise NotImplementedError


def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""
    victorias = {}
    for p in partidas:
            if esta_terminada(p):
                victorias[p.jugador] = victorias.get(p.jugador, 0) + 1
    if not victorias:
          return (None, 0)
    mejor = min(victorias.keys(), key=lambda nombre: (-victorias[nombre], nombre))
    return (mejor, victorias[mejor])

    raise NotImplementedError


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    mejores_con_fecha = {}
    for p in partidas:
        if not esta_terminada(p):
            continue

        marca_actual = (p.segundos, p.fecha)
        if p.tablero not in mejores_con_fecha:
            mejores_con_fecha[p.tablero] = (p.jugador, p.segundos, p.fecha)
        else:
            seg_guardado, fecha_guardada = mejores_con_fecha[p.tablero]
            if marca_actual < (seg_guardado, fecha_guardada):
                mejores_con_fecha[p.tablero] = (p.jugador, p.segundos, p.fecha)

    resultado = {}
    for tablero, (jugador, segundos, _) in mejores_con_fecha.items():
        resultado[tablero] = (jugador, segundos)
    return resultado
    raise NotImplementedError


def partidas_por_mes(partidas: list, jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    conteo = {}
    for p in partidas:
        if jugador is not None and p.jugador != jugador:
            continue
        mes = p.fecha.strftime("%Y-%m")
        conteo[mes] = conteo.get(mes, 0) + 1
    return conteo
    raise NotImplementedError
