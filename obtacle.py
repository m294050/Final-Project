import pygame
import math

FISH_SPEED = 2

class Obstacle(pygame.sprite.Sprite):
    def __init__(self,position, vx, vy):
        super().__init__()
        self.orig_image = pygame.image.load('player.png')
        self.orig_image.set_colorkey((255,0,255))
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        self.x = position[0]
        self.y = position[1]
        self.vx = vx
        self.vy = vy
        # theta = artctan (delta y/delta x)
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            degrees = self.get_angle(event.pos)
            rad_angle = math.radians(degrees)
            self.vy = -1*FISH_SPEED*math.sin(rad_angle)
            self.vx = FISH_SPEED*math.cos(rad_angle)
            self.image = pygame.transform.rotate(self.orig_image, degrees)
            print(f"Angle ={degrees}, vx={self.vx}, vy={self.vy}")
            
    def update(self):
        self.vy += .1
        
        self.x += self.vx
        self.y += self.vy
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)
        
    def get_angle(self, mouse_position):
        # angle between player and mouse
        player_x = self.rect.centerx
        player_y = self.rect.centery
        cursor_x = mouse_position[0]
        cursor_y = mouse_position[1]
        delta_y = player_y - cursor_y # y values are flipped
        delta_x = cursor_x - player_x
        rad_angle = math.atan2(delta_y, delta_x) # but this only gives -pi to pi
        degrees = math.degrees(rad_angle)
        return degrees
    
class Meteor(Obstacle)
    def __init__(self,position, vx, vy):
        super().__init__():

