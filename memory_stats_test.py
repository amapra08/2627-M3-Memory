from memory_stats import *

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.


def test_lee_partidas(partidas):
    print(f"Número de partidas leídas: {len(partidas)}")
    print("Las dos primeras partidas son:", partidas[:2])
    print("Las dos últimas partidas son:", partidas[-2:])

def test_ranking(partidas, dificultad=None, n=3):
    print(f"Las {n} mejores partidas de dificultad {dificultad} son:")
    for jugador, movimientos, segundos in ranking(partidas, dificultad=dificultad, n=n):
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")

def test_jugador_con_mas_victorias(partidas):
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f"El jugador con más victorias es {jugador} con {victorias} partidas terminadas.")

def test_mejor_tiempo_por_tablero(partidas):
    mejores = mejor_tiempo_por_tablero(partidas)
    for tablero, (jugador, segundos) in mejores.items():
        print(f"En el tablero {tablero.filas}x{tablero.columnas} el mejor tiempo es de {jugador} con {segundos} segundos." )

def test_partidas_por_mes(partidas, jugador=None):
    print(f"Las partidas por mes del jugador {jugador} son:")
    por_mes = partidas_por_mes(partidas, jugador=jugador)
    for mes, total in por_mes.items():
        print(f"{mes}: {total}")


def test_casos_borde():
    print("TEST casos borde")
    print("ranking([]):", ranking([]))
    print("partidas_por_mes([]):", partidas_por_mes([]))

    tablero_prueba = Tablero(2, 2)
    fecha_prueba = datetime(2026, 10, 1, 12, 0)
    empate_victorias = [
        Partida("T1", "Carlos", fecha_prueba, tablero_prueba, 3, 2, 25, "FACIL"),
        Partida("T2", "Álvaro", fecha_prueba, tablero_prueba, 4, 2, 30, "FACIL"),
    ]
    print("empate victorias:", jugador_con_mas_victorias(empate_victorias))
    print()

if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    test_lee_partidas(partidas)
    test_ranking(partidas, dificultad=None, n=3)
    test_ranking(partidas, dificultad="DIFICIL", n=3)
    test_ranking(partidas, dificultad="FACIL", n=5)
    test_jugador_con_mas_victorias(partidas)
    test_jugador_con_mas_victorias([])
    test_mejor_tiempo_por_tablero(partidas)
    test_partidas_por_mes(partidas, jugador=None)
    test_partidas_por_mes(partidas, jugador="Bruno Salas")
    test_partidas_por_mes(partidas, jugador="Nadie")
    test_casos_borde()