# ================================================================
# LABORATORIO - 8-PUZZLE
# Plantilla para estudiantes
# ================================================================
import numpy as np

class Puzzle8:

    def __init__(self, estado):
        """
        estado: lista de 9 valores que representa el tablero.
        El valor 0 representa el hueco.
        """

        # Convertimos la lista en una matriz 3x3
        self.estado = np.array(estado).reshape((3, 3))


    def mostrar(self):
        """Muestra el tablero por pantalla."""

        print(self.estado)


    def mover(self, direccion):
        """
        Mueve el hueco en la dirección indicada.

        direccion puede ser:
            'arriba', 'abajo', 'izquierda', 'derecha'

        Debe hacer que el tablero cambie únicamente si
        el movimiento es válido.
        """


        fila, col = np.where(self.estado == 0)
        fila = fila[0]
        col = col[0]


        movimientos = {
            'arriba': (-1, 0),
            'abajo': (1, 0),
            'izquierda': (0, -1),
            'derecha': (0, 1)
        }

        if direccion not in movimientos.keys():
            return False
        # ---------------------------------------------------------
        # PASO 4 - Calcular nueva posición del hueco
        # ---------------------------------------------------------
        df,dc = movimientos[direccion]
        nueva_fila = fila + df
        nueva_col = col + dc
        if nueva_fila < 0 or nueva_fila > 2 or nueva_col < 0 or nueva_col > 2:
            return False



        # ---------------------------------------------------------
        # PASO 5 - Comprobar límites
        # ---------------------------------------------------------
        # TODO

        # ---------------------------------------------------------
        # PASO 6 - Intercambiar hueco y ficha
        # ---------------------------------------------------------
        # TODO


    def sucesores(self):
        """
        Devuelve una lista con los estados alcanzables
        desde el estado actual mediante un movimiento.
        """

        sucesores = []

        movimientos = [
            'arriba', 'abajo', 'izquierda', 'derecha'
        ]

        for movimiento in movimientos:

            # TODO
            # 1. Crear una copia independiente
            # 2. Aplicar el movimiento a la copia
            # 3. Si es válido, guardar la copia
            pass

        return sucesores


# ================================================================
# PRIMERAS PRUEBAS
# ================================================================

estado_inicial = [1, 2, 3,
                   4, 5, 6,
                   7, 0, 8]

puzzle = Puzzle8(estado_inicial)

print('Estado inicial:')
puzzle.mostrar()

print('\nDespués de mover el hueco a la derecha:')
puzzle.mover('derecha')
puzzle.mostrar()

# Cuando tengas sucesores() funcionando, prueba:
# print('\nSucesores:')
# for sucesor in puzzle.sucesores():
#     sucesor.mostrar()
#     print()
