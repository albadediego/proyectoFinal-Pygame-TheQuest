from .pantallas import MenuPrincipal, PantallaJuego, PantallaRecords

class ControladorPantallas:
    def __init__(self, pantalla):
        self.pantalla = pantalla
        self.ejecutando = True
        self.pantalla_actual = MenuPrincipal(self)

    def cambiar_a(self, nueva):
        if nueva == "menu":
            self.pantalla_actual = MenuPrincipal(self)
        elif nueva == "juego":
            self.pantalla_actual = PantallaJuego(self)
        elif nueva == "records":
            self.pantalla_actual = PantallaRecords(self)
        elif nueva == "salir":
            self.ejecutando = False

    def actualizar(self):
        self.pantalla_actual.actualizar()

    def dibujar(self):
        self.pantalla_actual.dibujar(self.pantalla)
