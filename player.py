import pygame
import math
from pygame.sprite import Sprite

jump_speed = 10
degrees = 90

class Player(Sprite):
    def __init__(self, images, jumping_images, x_position, y_position):
        super().__init__()
        self.images = images # list
        self.jumping_images = jumping_images
        self.frame = 0
        self.frame_index = 0
        self.image = self.images[self.frame]
        self.rect = self.image.get_rect()
        self.rect.x = x_position
        self.rect.bottom = y_position
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.ground = y_position
        self.vy = 0
        self.grounded = True
        
    def jump(self):
        if self.grounded:
            rad_angle = math.radians(degrees)
            self.vy = -1*jump_speed*math.sin(rad_angle)
            self.grounded = False
        
    def update(self):
        self.vy += .5 # gravity
        self.y += self.vy
        self.rect.y = int(self.y)
        if self.rect.bottom >= self.ground: # prevent dino from falling into oblivion
            self.rect.bottom = self.ground
            self.y = float(self.rect.y)
            self.vy = 0
            self.grounded = True
        if self.grounded:
            self.animate()
        elif self.vy < 0: # going up
            self.image = self.jumping_images[0]
        else: # going down
            self.image = self.jumping_images[1] 
                
    def animate(self):
        self.frame_index += 1
        if self.frame_index >= 6:
            self.frame_index = 0
            self.frame +=1
            if self.frame >= len(self.images):
                self.frame = 0
            self.image = self.images[self.frame]
