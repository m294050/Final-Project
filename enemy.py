import pygame
from pygame.sprite import Sprite
from background import Background

# enemies = ..
# enemy_speed = ..

class Enemy(Background):
    def __init__(self, image, speed, x_position, y_position):
        super().__init__(image, speed, x_position)
        self.rect.bottom = y_position # pygame rect attrbitue

# child class of bckground. like electric car to car

