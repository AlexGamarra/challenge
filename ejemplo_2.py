import random




class Juego:
    def __init__(self, filas=6, columnas=6, max_turnos=20, diagonales=False):
        self.filas = filas
        self.columnas = columnas
        self.max_turnos = max_turnos
        self.diagonales = diagonales

        # Posiciones iniciales
        self.raton = (filas-1, columnas-1)  # abajo derecha
        self.gato = (0, 0)                  # arriba izquierda

        self.turno = 0 # Contador de turnos completos
        self.jugador_actual = "raton"       # comienza el ratón

    
    # Mostrar tablero
    
    def mostrar_tablero(self):
        for i in range(self.filas):
            fila = []
            for j in range(self.columnas):
                if (i,j) == self.gato:
                    fila.append("G")
                elif (i,j) == self.raton:
                    fila.append("R")
                else:
                    fila.append(".")
            print(" ".join(fila)) # Imprime la fila completa
        print("-"*20) # Línea divisoria

    
    # Movimientos legales
    
    def movimientos_legales(self, quien):
        x, y = self.raton if quien=="raton" else self.gato
        direcciones = [(1,0), (-1,0), (0,1), (0,-1)]
        if self.diagonales:
            direcciones += [(1,1),(1,-1),(-1,1),(-1,-1)]
        movimientos = []
        for dx, dy in direcciones:
            nx, ny = x+dx, y+dy #agregar movimientos dentro del tablero
            if 0 <= nx < self.filas and 0 <= ny < self.columnas:
                movimientos.append((nx,ny))
        movimientos.append((x,y))  # quedarse quieto
        return movimientos

    
    # Mover 
    
    def mover(self, quien, movimiento):
        if quien=="raton":
            self.raton = movimiento # Actualiza posición del ratón
            self.jugador_actual = "gato" # Cambia turno al gato
        else:
            self.gato = movimiento
            self.jugador_actual = "raton"
            self.turno += 1 # Incrementa turno completo

    
    # Ver si el juego terminó
    
    def es_final(self):
        if self.raton == self.gato:
            return True, "gato"
        if self.turno >= self.max_turnos:
            return True, "raton"
        return False, None

    
    # Distancia Manhattan
    
    @staticmethod
    def distancia(a,b):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    
    # Evaluación heurística
    
    def evaluar(self):
        if self.raton == self.gato:
            return -9999 # Peor situación para el ratón
        return Juego.distancia(self.raton, self.gato) # Cuanto más lejos, mejor


# Minimax 
#
def minimax_simple(juego, profundidad, maximizando):
    final, ganador = juego.es_final()  # Verifica si el juego terminó
    if final or profundidad == 0:
        return juego.evaluar(), None

    mejor_movimiento = None

    if maximizando:  # ratón
        mejor_valor = -float("inf")
        for mov in juego.movimientos_legales("raton"): # Prueba todos los movimientos
            # mover temporal
            original = juego.raton
            juego.raton = mov # Simula movimiento
            juego.jugador_actual = "gato"
            
            valor, _ = minimax_simple(juego, profundidad-1, False)

            if valor > mejor_valor: # Si es mejor, lo guardamos
                mejor_valor = valor
                mejor_movimiento = mov

            juego.raton = original
            juego.jugador_actual = "raton"

        return mejor_valor, mejor_movimiento

    else:  # gato
        mejor_valor = float("inf")
        for mov in juego.movimientos_legales("gato"):
            original = juego.gato
            juego.gato = mov
            juego.jugador_actual = "raton"
            
            valor, _ = minimax_simple(juego, profundidad-1, True)

            if valor < mejor_valor:
                mejor_valor = valor
                mejor_movimiento = mov

            juego.gato = original
            juego.jugador_actual = "gato"

        return mejor_valor, mejor_movimiento


# Simulación principal

def jugar(filas=6, columnas=6, profundidad=3, diagonales=False, max_turnos=20):
    juego = Juego(filas, columnas, max_turnos, diagonales)
    
    while True:
        final, ganador = juego.es_final()
        if final:
            juego.mostrar_tablero()
            print(f"Juego terminado en {juego.turno} turnos. Ganador: {ganador}")
            break

        print(f"Turno: {juego.turno}, Juega: {juego.jugador_actual}")
        juego.mostrar_tablero()

        # Movimiento inteligente
        if juego.jugador_actual=="raton":
            _, mov = minimax_simple(juego, profundidad, True)
            if mov is None:
                mov = random.choice(juego.movimientos_legales("raton"))
            juego.mover("raton", mov)
        else:
            _, mov = minimax_simple(juego, profundidad, False)
            if mov is None:
                mov = random.choice(juego.movimientos_legales("gato"))
            juego.mover("gato", mov)


# Programa principal

if __name__ == "__main__":
    jugar(filas=5, columnas=5, profundidad=3, diagonales=True, max_turnos=15)

