import pygame
from .figuras_class import Nave, Obstaculo, PlanetaMediaLuna
from theQuestApp.puntuaciones_db import mejores_resultados, comprueba_puntuacion, insertar_record

# Color usado en las pantallas
COLOR_TXT = (230, 230, 230)

class MenuPrincipal:
    
    #Pantalla inicial del juego.
    #Muestra título y opciones: iniciar partida o salir.
    def __init__(self, controlador):
        self.controlador = controlador
        self.fuente_titulo = pygame.font.SysFont(None, 64)
        self.font = pygame.font.SysFont(None, 28)
        #Cargo el fondo y lo adapto a la pantalla
        self.fondo = pygame.image.load("theQuestApp/images/espacio.jpg").convert()
        self.fondo = pygame.transform.scale(self.fondo, (900, 600))

    def actualizar(self, events):
        #Se procesan los eventos del jugador segun la tecla pulsada
        for event in events:
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.controlador.cambiar_a("salir")
                if event.key == pygame.K_SPACE:
                    self.controlador.cambiar_a("intro")

    def dibujar(self, pantalla):
        pantalla.blit(self.fondo, (0, 0))
        t1 = self.fuente_titulo.render("THE QUEST", True, COLOR_TXT)
        t2 = self.font.render("ESPACIO: jugar  ·  ESC: salir", True, COLOR_TXT)
        pantalla.blit(t1, t1.get_rect(center=(450, 220)))
        pantalla.blit(t2, t2.get_rect(center=(450, 300)))


class PantallaJuego:

    #Pantalla principal del juego.
    #Contiene la lógica del juego, colisiones, puntuación, etc.
    def __init__(self, controlador):

        self.controlador = controlador
        
        self.nave = Nave(y=300)
        
        self.font = pygame.font.SysFont(None, 28)
        
        self.puntos = 0
        self.vidas = 3
        self.nivel = 1
        
        self.obstaculos = []
        #Temporizador para controlar cuando aparecen los obstaculos
        self.timer_obstaculos = 0
        self.spawn_interval = 1.5 #segundos
        #Velocidad de los obstaculos que aumenta con el nivel
        self.velocidad_base = 200
        
        self.obstaculos_generados = 0
        self.max_obstaculos = 15 #Total de obstaculos por nivel

        self.finalizando_nivel = False
        self.timer_fin_nivel = 0

        self.planeta = PlanetaMediaLuna(x=1000, y=300)

        self.aterrizando = False
        self.planeta_visible = False #Planeta solo al final de cada nivel
        self.planeta_timer = 0
        self.iniciar_nave = False
        self.angulo = 0
        self.rotando = False
        self.rotacion_completa = False
        self.mostrar_mensaje = False
        self.nave.aterrizaje_completo = False

        # Sonidos y efectos
        self.sonido_explosion = pygame.mixer.Sound("theQuestApp/sounds/explosion.wav")
        self.sonido_explosion.set_volume(0.5) #Volumen al 50%
        self.explosion_img = pygame.image.load("theQuestApp/images/explosion.png").convert_alpha()
        self.explosion_img = pygame.transform.scale(self.explosion_img, (120, 120))
        self.explosion_pos = None
        self.explosion_timer = 0
        self.tiempo_explosion = 0.5

        #Invulnerabilidad despues de colision
        self.invulnerable = False
        self.temporizador_invulnerabilidad = 0
        self.tiempo_invulnerable = 1.5 #Duracion de la invulneravilidad

        # Fondo juego
        self.fondo = pygame.image.load("theQuestApp/images/fondoespacial.jpg").convert()

    def actualizar(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.controlador.cambiar_a("records")
                elif self.mostrar_mensaje:
                    if self.nivel == 3:
                        if event.key == pygame.K_SPACE:
                            self.__init__(self.controlador)  # Reinicia sin guardar
                        elif event.key == pygame.K_RETURN:
                            # Aquí comprobamos si entra en el ranking
                            if comprueba_puntuacion(self.puntos, limit=5):
                                self.controlador.cambiar_a("iniciales", puntuacion=self.puntos)
                            else:
                                self.controlador.cambiar_a("records")
                    else:
                        if event.key == pygame.K_SPACE:
                            self.subir_nivel()

        if self.mostrar_mensaje:
            return

        self.nave.actualizar()
        #Aumentamos puntuacion continuamente
        self.puntos += 1
        dt = 1 / 60

        # Generar obstáculos si no se acabo el nivel
        if not self.finalizando_nivel:
            self.timer_obstaculos += dt
            if self.timer_obstaculos >= self.spawn_interval:
                self.timer_obstaculos = 0
                #Se crea un nuevo obstaculo con velocidad y nivel actuales
                self.obstaculos.append(Obstaculo(velocidad_base=self.velocidad_base, nivel=self.nivel))
                self.obstaculos_generados += 1

        # Actualizar obstáculos y borran los que salen de la pantalla
        for o in self.obstaculos[:]: #Uso una copia de la lista para evitar errores al eliminar
            o.actualizar(dt)
            if o.rect.right < 0: #Cuando el obstaculo sale por la izquierda se borra
                self.obstaculos.remove(o)

        # Actualizar temporizadores de la explosion
        if self.explosion_pos:
            self.explosion_timer += dt
            if self.explosion_timer >= self.tiempo_explosion:
                self.explosion_pos = None #Pasado el tiempo se oculta la explosion

        #Actualizo temporizador de invulnerabilidad
        if self.invulnerable:
            self.temporizador_invulnerabilidad += dt
            if self.temporizador_invulnerabilidad >= self.tiempo_invulnerable:
                self.invulnerable = False

        #Se detectan las colisiones entre nave y obtaculo
        for obstaculo in self.obstaculos[:]:
            if self.nave.rect.colliderect(obstaculo.rect) and not self.invulnerable:
                #Se reproduce el sonido
                self.sonido_explosion.play()
                #Se muestra la imagen de la explosion
                self.explosion_pos = self.nave.rect.center
                self.explosion_timer = 0
                #Quito una vida y 50 puntos y no permito numeros negativos
                self.vidas -= 1
                self.puntos = max(0, self.puntos - 50) 
                #Elimino obstaculo
                self.obstaculos.remove(obstaculo)
                #Activo invulnerabiliad
                self.invulnerable = True
                self.temporizador_invulnerabilidad = 0
                #Reinicio la posicion de la nave
                self.nave.rect.x = 20
                self.nave.rect.centery = 300
                self.nave.vel_y = 0

                #Si pierdo todas las vidas
                if self.vidas <= 0:
                    #Miro si la punntuacion entra en el top 5
                    if comprueba_puntuacion(self.puntos, limit=5):
                        #Si entro, voy a la pantalla para introducir iniciales
                        self.controlador.cambiar_a("iniciales", puntuacion=self.puntos)
                    else:
                        #Sino voy a records
                        self.controlador.cambiar_a("records")
                break

        #Veo si se han generado todos los obstaculos del nivel
        if self.obstaculos_generados >= self.max_obstaculos and not self.finalizando_nivel:
            self.finalizando_nivel = True
        #Nivel terminado, no quedan obstaculos, se muestra el planeta
        if self.finalizando_nivel and not self.obstaculos and not self.planeta_visible:
            self.planeta_visible = True
            self.nave.en_secuencia_aterrizaje = True
        if self.planeta_visible:
            self.planeta.actualizar()
            #Cuando el planeta llega a la posicion, se mueve la nave
            if self.planeta.rect.left <= 750 and not self.iniciar_nave:
                self.iniciar_nave = True
                self.nave.y_destino = self.planeta.rect.centery
                self.nave.planeta_x = self.planeta.rect.left
            #Se mueve poco a poco hacia el planeta y se inicia la rotacion
            if self.iniciar_nave and not self.nave.rotando and not self.nave.aterrizando and not self.nave.rotacion_completa:
                distancia = self.planeta.rect.left - self.nave.rect.right
                if distancia > 30:
                    self.nave.rect.x += min(4, distancia)
                else:
                    self.nave.rotando = True
                    self.nave.y_destino = self.planeta.rect.centery
                    self.nave.planeta_x = self.planeta.rect.left
                    self.nave.rect.centery = self.planeta.rect.centery
            #Se muestra mensaje si el aterrizaje se completo
            if self.nave.aterrizaje_completo and not self.mostrar_mensaje:
                self.mostrar_mensaje = True

    #Se reinician los parametros para pasar al siguiente nivel
    def subir_nivel(self):
        if self.nivel < 3:
            self.nivel += 1
            self.spawn_interval *= 0.8 #Los obstaculos aparecen mas rapido
            self.velocidad_base += 100 #Son mas rapidos
            self.max_obstaculos += 5 #Salen mas obstaculos por nivel
            #Reinicio contadores y posicion de la nave
            self.obstaculos_generados = 0
            self.finalizando_nivel = False
            self.planeta_timer = 0
            self.planeta_visible = False
            self.iniciar_nave = False
            self.nave.rect.x = 20
            self.nave.rect.centery = 300
            self.nave.angulo = 0
            self.nave.rotando = False
            self.nave.aterrizando = False
            self.nave.rotacion_completa = False
            #Se esconde el planeta fuera de la pantalla
            self.planeta.rect.x = 900
            self.mostrar_mensaje = False
            self.nave.aterrizaje_completo = False
            self.nave.en_secuencia_aterrizaje = False

    def dibujar(self, pantalla):
        #Se dibuja en la pantalla el fondo, los obstaculos, el planeta y la explosion
        pantalla.blit(self.fondo, (0, 0))

        for o in self.obstaculos:
            o.dibujar(pantalla)

        if self.planeta_visible:
            self.planeta.dibujar(pantalla)
        
        if self.explosion_pos:
            rect_exp = self.explosion_img.get_rect(center=self.explosion_pos)
            pantalla.blit(self.explosion_img, rect_exp)
        #La nave parpadea si esta invulnerable despues de una explosion
        if not self.invulnerable or int(pygame.time.get_ticks() / 100) % 2 == 0:
            self.nave.dibujar(pantalla)

        #Barra de informacion del jugador
        barra_info = self.font.render(f"Puntos: {self.puntos}   Vidas: {self.vidas}", True, COLOR_TXT)
        pantalla.blit(barra_info, (10, 10))
        nivel_txt = self.font.render(f"Nivel: {self.nivel}", True, COLOR_TXT)
        pantalla.blit(nivel_txt, (10, 40))

        #Mensaje al finalizar nivel
        if self.mostrar_mensaje:
            if self.nivel == 3:
                txt = ["FELICIDADES!!!!!", 
                "Fin del juego",
                "pulsa ESPACIO para volver a jugar ",
                "o ENTER para ir a la pantalla de puntuaciones"]
            else:
                txt = ["Pulsa ESPACIO para continuar al siguiente nivel"]
            # Posición inicial Y
            y_inicial = 450
            espacio_lineas = 30  #Espacio entre líneas
            #Recorro la lista txt
            for i, linea in enumerate(txt):
                #Convierto a imagen el texto
                superficie_texto = self.font.render(linea, True, COLOR_TXT)
                #Miro su dimension y lo coloco en la pantalla
                rect_texto = superficie_texto.get_rect(center=(450, y_inicial + i * espacio_lineas))
                pantalla.blit(superficie_texto, rect_texto)


class PantallaRecords:
    
    #Se muestran los mejores records del juego, es decir, las puntuaciones mas altas.
    def __init__(self, controlador):
        self.controlador = controlador
        self.font_big = pygame.font.SysFont(None, 54)
        self.font = pygame.font.SysFont(None, 26)
        self.fondo = pygame.image.load("theQuestApp/images/cielo.jpg").convert()
        self.fondo = pygame.transform.scale(self.fondo, (900, 600))

    def actualizar(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.controlador.cambiar_a("menu")
                if event.key == pygame.K_SPACE:
                    self.controlador.cambiar_a("juego")

    def dibujar(self, pantalla):
        pantalla.blit(self.fondo, (0, 0))
        t1 = self.font_big.render("MEJORES PUNTUACIONES", True, COLOR_TXT)
        pantalla.blit(t1, t1.get_rect(center=(450, 100)))
        #Se obtienen los mejores 5 resultados
        records = mejores_resultados(5)

        y = 180
        for i, (iniciales, puntuacion) in enumerate(records, 1):
            txt = self.font.render(f"{i}. {iniciales} — {puntuacion}", True, COLOR_TXT)
            pantalla.blit(txt, (350, y))
            y += 40

        instrucciones = self.font.render("ESPACIO: nueva_pantalla partida · ESC: menú", True, COLOR_TXT)
        pantalla.blit(instrucciones, instrucciones.get_rect(center=(450, 520)))


class PantallaIntro:

    #Pantalla de introducción del juego. Se cuenta la historia y las instrucciones básicas.
    def __init__(self, controlador):
        self.controlador = controlador
        self.fuente_titulo = pygame.font.SysFont(None, 64)
        self.font = pygame.font.SysFont(None, 28)
        self.fuente_pequenia = pygame.font.SysFont(None, 24)
        #Se registra el momento en el que se crea la pantalla (en milisegundos)
        self.tiempo_inicio = pygame.time.get_ticks()
        #Tiempo que dura la pantalla antes de volver al menu principal
        self.tiempo_maximo = 20000 #20 segundos
        self.fondo = pygame.image.load("theQuestApp/images/cielo.jpg").convert()
        self.fondo = pygame.transform.scale(self.fondo, (900, 600))

    def actualizar(self, events):
        tiempo_actual = pygame.time.get_ticks()
        if tiempo_actual - self.tiempo_inicio >= self.tiempo_maximo:
            self.controlador.cambiar_a("menu")
            return

        for event in events:
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.controlador.cambiar_a("juego")
                elif event.key == pygame.K_x:
                    self.controlador.cambiar_a("instrucciones")
                elif event.key == pygame.K_ESCAPE:
                    self.controlador.cambiar_a("menu")

    def dibujar(self, pantalla):
        pantalla.blit(self.fondo, (0, 0))

        titulo = self.fuente_titulo.render("THE QUEST", True, COLOR_TXT)
        pantalla.blit(titulo, titulo.get_rect(center=(450, 100)))

        #Historia del juego
        historia = [
            "En el año 3058, la Tierra ya no es habitable.",
            "Como piloto de la nave 'Aura', tu misión es",
            "encontrar un nuevo planeta para el futuro de la raza humana.",
            "",
            "Debes esquivar los obstáculos espaciales",
            "y aterrizar con precisión en el planeta seguro.",
            "¡Nuestro destino está en tus manos!"
        ]

        y_vertical = 180
        for linea in historia:
            if linea == "":
                y_vertical += 10 #Si la linea esta vacia añado un espacio extra
                continue
            texto = self.font.render(linea, True, COLOR_TXT)
            pantalla.blit(texto, texto.get_rect(center=(450, y_vertical)))
            y_vertical += 32

        #Instrucciones de los controles
        controles = [
            "ESPACIO: comenzar la misión",
            "X: ver instrucciones",
            "ESC: volver al menú principal"
        ]
        y_vertical = 420
        for linea in controles:
            txt = self.fuente_pequenia.render(linea, True, (200, 200, 200))
            pantalla.blit(txt, txt.get_rect(center=(450, y_vertical)))
            y_vertical += 28

        tiempo_restante = max(0, (self.tiempo_maximo - (pygame.time.get_ticks() - self.tiempo_inicio)) // 1000)
        timer_txt = self.fuente_pequenia.render(f"Volverá al menú en {tiempo_restante}s", True, (180, 180, 180))
        pantalla.blit(timer_txt, timer_txt.get_rect(center=(450, 550)))


class PantallaInstrucciones:
    
    #La pantalla con las instrucciones del juego.
    def __init__(self, controlador):
        self.controlador = controlador
        self.fuente_titulo = pygame.font.SysFont(None, 54)
        self.font = pygame.font.SysFont(None, 28)
        self.fuente_pequenia = pygame.font.SysFont(None, 24)
        self.fondo = pygame.image.load("theQuestApp/images/cielo.jpg").convert()
        self.fondo = pygame.transform.scale(self.fondo, (900, 600))

    def actualizar(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_x:
                    self.controlador.cambiar_a("intro")

    def dibujar(self, pantalla):
        pantalla.blit(self.fondo, (0, 0))

        titulo = self.fuente_titulo.render("INSTRUCCIONES", True, COLOR_TXT)
        pantalla.blit(titulo, titulo.get_rect(center=(450, 80)))
        
        #Instrucciones del juego
        instrucciones = [
            "- Usa las teclas ARRIBA y ABAJO para mover la nave verticalmente.",
            "- Esquiva los obstáculos espaciales (alienigenas, monstruos y meteoritos).",
            "- Al final de cada nivel, un planeta aparecerá a la derecha.",
            "- La nave iniciará automáticamente su secuencia de aterrizaje.",
            "- ¡No pulses nada durante el aterrizaje! Es automático.",
            "",
            "Al completar los 3 niveles, habrás salvado a la humanidad."
        ]

        y = 160
        for linea in instrucciones:
            if linea == "":
                y += 10
                continue
            txt = self.font.render(linea, True, COLOR_TXT)
            pantalla.blit(txt, (50, y))
            y += 36

        volver = self.fuente_pequenia.render("Pulsa X o ESC para volver", True, (200, 200, 200))
        pantalla.blit(volver, volver.get_rect(center=(450, 550)))


class PantallaIniciales:
    
    #Pantalla para ingresar las iniciales del jugador cuando consigue un récord.
    def __init__(self, controlador, puntuacion):
        self.controlador = controlador
        self.puntuacion = puntuacion
        self.iniciales = ["_", "_", "_"]
        self.indice = 0
        self.font = pygame.font.SysFont(None, 48)
        self.fuente_pequenia = pygame.font.SysFont(None, 28)
        self.fondo = pygame.image.load("theQuestApp/images/cielo.jpg").convert()
        self.fondo = pygame.transform.scale(self.fondo, (900, 600))

    def actualizar(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                self.controlador.cambiar_a("salir")
            elif event.type == pygame.KEYDOWN:
                #Si el jugador escribe una letra y no es la tercera
                #Se guarda en mayusculas en la posicion actual
                if self.indice < 3 and event.unicode.isalpha():
                    self.iniciales[self.indice] = event.unicode.upper()
                    self.indice += 1
                #Si el juegador pulsa retroceder se reestablece la posicion a la inicial
                elif event.key == pygame.K_BACKSPACE and self.indice > 0:
                    self.indice -= 1
                    self.iniciales[self.indice] = "_"
                #Si el jugador pulsa Enter y ha puesto las 3 iniciales 
                #se añade a la base de datos
                elif event.key == pygame.K_RETURN and self.indice == 3:
                    iniciales_str = "".join(self.iniciales)
                    insertar_record(iniciales_str, self.puntuacion)
                    self.controlador.cambiar_a("records")

    def dibujar(self, pantalla):
        pantalla.blit(self.fondo, (0, 0))

        txt1 = self.font.render("¡NUEVO RÉCORD!", True, COLOR_TXT)
        pantalla.blit(txt1, txt1.get_rect(center=(450, 150)))
        #Se convierte la lista de iniciales en una cadena para mostrarla
        iniciales_str = "".join(self.iniciales)
        txt2 = self.font.render(iniciales_str, True, COLOR_TXT)
        pantalla.blit(txt2, txt2.get_rect(center=(450, 250)))

        txt3 = self.fuente_pequenia.render("Ingresa 3 iniciales. Usa BACKSPACE para borrar. ENTER para confirmar.", True, COLOR_TXT)
        pantalla.blit(txt3, txt3.get_rect(center=(450, 350)))