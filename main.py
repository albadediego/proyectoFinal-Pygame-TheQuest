import pygame
from theQuestApp.controlador_pantallas import ControladorPantallas

# Iniciamos Pygame
pygame.init()

# Configuramos la pantalla del juego
pygame.display.set_caption("The Quest")
screen = pygame.display.set_mode((900, 600))
clock = pygame.time.Clock()

# Creamos el controlador principal del juego
controlador = ControladorPantallas(screen)

# Bucle principal del juego, actualizamos logica, dibujamos en pantalla 
# y actualizamos la pantalla
while controlador.ejecutando:
    controlador.actualizar()
    controlador.dibujar()
    pygame.display.flip()

    # Controlamos los FPS
    clock.tick(60)

# Salimos del juego
pygame.quit()