import pygame
from pygame.sprite import Sprite

layers = ['sky', 'volcano', 'far_jungle', 'mid_jungle', 'ground', 'foreground']
speeds = [0, 1, 2, 3, 5, 7]

class Background(Sprite):
    # background components  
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