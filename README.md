# challenge
# Juego de Gato y Ratón

## Qué es
Un juego en Python donde un ratón y un gato se mueven en un tablero 2D.  
- El ratón intenta escapar y el gato intentar atraparlo.  
- Movimientos: arriba, abajo, izquierda, derecha y opcionalmente diagonales.  
- El juego usa un **Minimax simplificado** para decisiones inteligentes.

## Qué funcionó
- Tablero y movimientos funcionan correctamente.
- Minimax simple hace que los jugadores actúen inteligentemente.
- Fácil de cambiar tamaño de tablero, turnos y profundidad.

## Qué fue un desastre
- Al principio intenté usar poda alfa-beta y copias profundas, pero era difícil de seguir.
- La recursión me confundía al principio.

## Mi mejor "¡ajá!"
- Descubrí que simular y deshacer movimientos era suficiente para Minimax sin usar copias profundas.
- Entendí cómo la distancia Manhattan guía la inteligencia de los jugadores.

