# ================================================================
# LABORATORIO - 8-PUZZLE
# Plantilla para estudiantes
# ================================================================
import numpy as np

class Puzzle8:

    def __init__(self, estado):
        # Convertimos la lista en una matriz 3x3
        self.estado = np.array(estado).reshape((3, 3))


    def mostrar(self):
        print(self.estado)


    def mover(self, direccion):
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
        
        df,dc = movimientos[direccion]
        nueva_fila = fila + df
        nueva_col = col + dc

        if nueva_fila < 0 or nueva_fila > 2 or nueva_col < 0 or nueva_col > 2:
            return False

        self.estado[fila,col] = self.estado[nueva_fila,nueva_col]
        self.estado[nueva_fila,nueva_col] = 0
        return True     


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
            copia = Puzzle8(self.estado)
            if copia.mover(movimiento):
                sucesores.append(copia)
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


print('\nSucesores:')
for sucesor in puzzle.sucesores():
    sucesor.mostrar()
    print()
