import pygame

class Nave:
    def __init__(self, x=20, y=300):
        self.image = pygame.Surface((60, 40), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, (120, 200, 255), [(0,0),(0,40),(60,20)])
        self.rect = self.image.get_rect(left=x, centery=y)
        self.vel_y = 0
        self.acel = 900
        self.friccion = 1800
        self.max_vel = 350
        self.limite = 600

    def actualizar(self):
        dt = 1 / 60
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.vel_y -= self.acel * dt
        elif keys[pygame.K_DOWN]:
            self.vel_y += self.acel * dt
        else:
            if self.vel_y > 0:
                self.vel_y = max(0, self.vel_y - self.friccion * dt)
            elif self.vel_y < 0:
                self.vel_y = min(0, self.vel_y + self.friccion * dt)

        self.vel_y = max(-self.max_vel, min(self.max_vel, self.vel_y))
        self.rect.y += int(self.vel_y * dt)

        if self.rect.top < 0:
            self.rect.top = 0; self.vel_y = 0
        if self.rect.bottom > self.limite:
            self.rect.bottom = self.limite; self.vel_y = 0

    def dibujar(self, screen):
        screen.blit(self.image, self.rect)
