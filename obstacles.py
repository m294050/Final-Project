import pygame
from pygame.sprite import Sprite

class Obstacles(Sprite):
    def __init__(self, image, speed, position):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.x = position
        self.rect.y = 0
        self.x = float(self.rect.x)
        self.speed = speed

    def check_disappeared(self):
        if self.x <= -self.rect.width:
            return True
        else:
            return False
        
    def update(self):
        self.x -= self.speed
        self.rect.x = self.x

# child class of bckground
# use enemy fish or block game as start
