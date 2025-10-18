import pygame
from theQuestApp.controlador_pantallas import ControladorPantallas

pygame.init()
pygame.display.set_caption("The Quest")
screen = pygame.display.set_mode((900, 600))
clock = pygame.time.Clock()

controlador = ControladorPantallas(screen)

while controlador.ejecutando:
    controlador.actualizar()
    controlador.dibujar()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
