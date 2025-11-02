import pygame
import random

class Nave:

    #Es la nave espacial del jugador. Movimiento, rotación y aterrizaje.
    def __init__(self, x=20, y=300):
        #Cargo la imagen de la nave con posicion inicial horizontal en 20 y vertical en 300
        self.image_original = pygame.image.load("theQuestApp/images/nave.png").convert_alpha()
        self.image_original = pygame.transform.scale(self.image_original, (100, 60))#Escalo la imagen
        self.image = self.image_original  #Utilizo 'image' para la rotacion, dejo 'image_original' intacta
        self.rect = self.image.get_rect(left=x, centery=y)

        #Estado de la nave
        self.angulo = 0
        self.rotando = False
        self.aterrizando = False
        self.y_destino = 400
        self.rotacion_completa = False
        self.vel_y = 0
        self.acel = 900
        self.desaceleracion = 1800
        self.max_vel = 350
        self.limite = 600
        self.planeta_x = 0
        self.aterrizaje_completo = False
        self.en_secuencia_aterrizaje = False

    def actualizar(self):
        dt = 1 / 60
        #Rotación de 180º antes de aterrizar
        if self.rotando:
            if self.angulo < 180:
                self.angulo += 2
            else:
                #Al llegar a los 180º se detiene la rotacion y se inicia el aterrizaje
                self.angulo = 180
                self.rotando = False
                self.aterrizando = True
                self.rotacion_completa = True
        #Mantengo fija la nave si el aterrizaje termino
        if self.aterrizaje_completo:
            self.angulo = 180

        # Aterrizaje automático
        if self.aterrizando:
            # Movimiento en horizontar hacia el planeta (eje X)
            if self.rect.right < self.planeta_x - 0:
                self.rect.x += 2

            # Movimiento vertical (eje Y)
            diff = self.y_destino - self.rect.centery
            if abs(diff) > 3:
                self.rect.centery += diff * 0.05
            else:
                self.rect.centery = self.y_destino

            #Finalizacion del aterrizaje, la nave cerca de planeta en X y en Y
            if self.rect.right >= self.planeta_x - 20 and abs(diff) <= 5:
                self.rect.centery = self.y_destino
                self.rect.right = self.planeta_x + 100 #Ajusto posicion para que el planeta aterrice en la nave
                self.aterrizando = False
                self.aterrizaje_completo = True
                return

        # Movimiento que no sean el aterrizaje
        if not self.en_secuencia_aterrizaje:
            keys = pygame.key.get_pressed()
            #Acelero segun la tecla que se toque
            if keys[pygame.K_UP]:
                self.vel_y -= self.acel * dt
            elif keys[pygame.K_DOWN]:
                self.vel_y += self.acel * dt
            else:
                #Desacelero para detener la nave
                if self.vel_y > 0:
                    self.vel_y = max(0, self.vel_y - self.desaceleracion * dt)
                elif self.vel_y < 0:
                    self.vel_y = min(0, self.vel_y + self.desaceleracion * dt)

            #Limito la velocidad maxima vertical
            self.vel_y = max(-self.max_vel, min(self.max_vel, self.vel_y))
            #Actualizo la posicion usando velocidad y tiempo
            self.rect.y += int(self.vel_y * dt)

            # Límites de la pantalla
            #Se detiene la nave al tocar la parte de arriba de la pantalla
            if self.rect.top < 0:
                self.rect.top = 0
                self.vel_y = 0 
            #Se detiene la nave al tocar la parte de abajo de la pantalla
            if self.rect.bottom > self.limite:
                self.rect.bottom = self.limite
                self.vel_y = 0 

    def dibujar(self, pantalla):
        if self.rotando or self.aterrizando or self.aterrizaje_completo:
            self.dibujar_rotada(pantalla)
        else:
            pantalla.blit(self.image, self.rect)

    def dibujar_rotada(self, pantalla):
        nave_rotada = pygame.transform.rotate(self.image, self.angulo)
        rect_rotado = nave_rotada.get_rect(center=self.rect.center)
        pantalla.blit(nave_rotada, rect_rotado)


class Obstaculo:

    #Son los obstáculos en el juego. Segun el nivel son alienígenas, monstruos o meteoritos.
    IMAGENES = None

    def __init__(self, x=900, velocidad_base=200, nivel=1):
        if Obstaculo.IMAGENES is None:
            #Cargo las imágenes
            Obstaculo.IMAGENES = [
                pygame.image.load("theQuestApp/images/aliens.png").convert_alpha(),
                pygame.image.load("theQuestApp/images/monstruo.png").convert_alpha(),
                pygame.image.load("theQuestApp/images/meteoritos.png").convert_alpha()
            ]
        #Se selecciona la imagen segun el nivel
        imagen_base = Obstaculo.IMAGENES[nivel - 1]
        #Velocidad y tamaño del los obstaculos en proporcion y aleatorios
        ancho = random.randint(70, 110)
        relacion = imagen_base.get_height() / imagen_base.get_width() #Evito deformar la imagen
        alto = int(ancho * relacion)
        self.image = pygame.transform.scale(imagen_base, (ancho, alto))

        self.rect = self.image.get_rect()
        self.rect.left = x
        self.rect.top = random.randint(0, 600 - self.rect.height)
        #Los obstaculos más grandes son más lentos
        self.velocidad = random.randint(velocidad_base, velocidad_base + 200) - (alto // 10)

    def actualizar(self, dt):
        self.rect.x -= int(self.velocidad * dt)

    def dibujar(self, pantalla):
        pantalla.blit(self.image, self.rect)


class PlanetaMediaLuna:
    
    #Es el planeta donde la nave aterriza al final de cada nivel.
    def __init__(self, x, y):
        self.image = pygame.image.load("theQuestApp/images/luna.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (1000, 1000))
        self.rect = self.image.get_rect(midleft=(x, y))

    def actualizar(self):
        if self.rect.left > 600:
            self.rect.x -= 2

    def dibujar(self, pantalla):
        pantalla.blit(self.image, self.rect)


