import pygame
from pygame.sprite import Sprite
from background import Background

ob_time = 0
objects = ['fallen_log', 'lava_pit', 'stump_short', 'stump_tall', 'thorn_bush', 'volcanic_boulder']
object_speed = 1

class Obstacles(Background):
    def __init__(self, image, speed, x_position, y_position):
        super().__init__(image, speed, x_position)
        self.rect.bottom = y_position # pygame rect attrbitue

# child class of bckground. like electric car to car
