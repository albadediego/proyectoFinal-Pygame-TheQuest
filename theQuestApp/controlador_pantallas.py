import pygame
from .pantallas import MenuPrincipal, PantallaJuego, PantallaRecords, PantallaIntro, PantallaInstrucciones, PantallaIniciales

class ControladorPantallas:

    #Controlador principal del juego. Se encarga de cambiar
    #entre los menús(pantalla principal, juego, instrucciones, etc).
    def __init__(self, pantalla):
        self.pantalla = pantalla
        self.ejecutando = True
        #Primera pantalla al acceder al juego es el menú principal
        self.pantalla_actual = MenuPrincipal(self)

    def cambiar_a(self, nueva_pantalla, **kwargs):
    
        #Cambia de una pantalla a otra, según el nombre que le digamos.
        #Puedes pasar datos extra (kwargs) como puntuaciones.
        if nueva_pantalla == "menu":
            self.pantalla_actual = MenuPrincipal(self)
        elif nueva_pantalla == "intro":
            self.pantalla_actual = PantallaIntro(self)
        elif nueva_pantalla == "instrucciones":
            self.pantalla_actual = PantallaInstrucciones(self)
        elif nueva_pantalla == "juego":
            self.pantalla_actual = PantallaJuego(self)
        elif nueva_pantalla == "records":
            self.pantalla_actual = PantallaRecords(self)
        elif nueva_pantalla == "iniciales":
            #Recibimos la puntuación para guardarla
            puntuacion = kwargs.get("puntuacion", 0)
            self.pantalla_actual = PantallaIniciales(self, puntuacion)
        elif nueva_pantalla == "salir":
            self.ejecutando = False

    def actualizar(self):
        events = pygame.event.get()
        self.pantalla_actual.actualizar(events)

    def dibujar(self):
        self.pantalla_actual.dibujar(self.pantalla)