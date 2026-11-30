import pygame
import math

class Projectile(pygame.sprite.Sprite):
    def __init__(self,image, position, vx, vy):
        super().__init__()
        angle = math.degrees(math.atan2(-vy, vx))
        self.image = pygame.transform.rotate(image, angle)
        self.rect = self.image.get_rect(center=position)
        self.x = position[0]
        self.y = position[1]
        self.vx = vx
        self.vy = vy
        
    def update(self):
        self.vy += .1
        
        self.x += self.vx
        self.y += self.vy
        self.rect.center = (int(self.x), int(self.y))
        if self.rect.top > 640 or self.rect.bottom < 0 or self.rect.right < 0 or self.rect.left > 640:
            self.kill()

