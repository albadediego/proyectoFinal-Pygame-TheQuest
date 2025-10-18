import pygame
from figuras_class import Nave

COLOR_BG = (10, 10, 25)
COLOR_TXT = (230, 230, 230)

class MenuPrincipal:
    def __init__(self, controlador):
        self.controlador = controlador
        self.font_title = pygame.font.SysFont(None, 64)
        self.font = pygame.font.SysFont(None, 28)

    def actualizar(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.controlador.cambiar_a("salir")
                if event.key == pygame.K_SPACE:
                    self.controlador.cambiar_a("juego")

    def dibujar(self, pantalla):
        pantalla.fill(COLOR_BG)
        t1 = self.font_title.render("THE QUEST", True, COLOR_TXT)
        t2 = self.font.render("ESPACIO: jugar  ·  ESC: salir", True, COLOR_TXT)
        pantalla.blit(t1, t1.get_rect(center=(450, 220)))
        pantalla.blit(t2, t2.get_rect(center=(450, 300)))


class PantallaJuego:
    def __init__(self, controlador):
        self.controlador = controlador
        self.nave = Nave(y=300)
        self.font = pygame.font.SysFont(None, 28)
        self.puntos = 0
        self.vidas = 3

    def actualizar(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.controlador.cambiar_a("records")
        self.nave.actualizar()
        self.puntos += 1

    def dibujar(self, pantalla):
        pantalla.fill(COLOR_BG)
        self.nave.dibujar(pantalla)
        hud = self.font.render(f"Puntos: {self.puntos}   Vidas: {self.vidas}", True, COLOR_TXT)
        pantalla.blit(hud, (10, 10))


class PantallaRecords:
    def __init__(self, controlador):
        self.controlador = controlador
        self.font_big = pygame.font.SysFont(None, 54)
        self.font = pygame.font.SysFont(None, 26)

    def actualizar(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.controlador.cambiar_a("menu")
                if event.key == pygame.K_SPACE:
                    self.controlador.cambiar_a("juego")

    def dibujar(self, pantalla):
        pantalla.fill(COLOR_BG)
        t1 = self.font_big.render("PANTALLA DE RÉCORDS", True, COLOR_TXT)
        t2 = self.font.render("ESPACIO: jugar de nuevo · ESC: menú", True, COLOR_TXT)
        pantalla.blit(t1, t1.get_rect(center=(450, 220)))
        pantalla.blit(t2, t2.get_rect(center=(450, 280)))
