import pygame
import sys
from background import *
from obstacles import *
from player import *
import time
import random

class Dinogame:
    def __init__(self):
        self.screen = pygame.display.set_mode((640, 640))
        self.background = pygame.sprite.Group()        
        self.clock = pygame.time.Clock()
        self.counter = 0
        self.time_elapsed = 1
        self.obstacles = pygame.sprite.Group()
        self.player = pygame.sprite.Group()
        
        # GET BACKGROUND FROM FILE
        for i in range(len(layers)):
            path = f'assets/backgrounds/day/{layers[i]}.png'
            image = pygame.image.load(path).convert_alpha()
            speed = speeds[i]
            self.background.add(Background(image, speed, 0))
            self.background.add(Background(image, speed, image.get_width()))
        
        # OBSTACLES
        x = 680 # off screen generation
        for i in range(len(objects)):
            path = f'assets/obstacles/{objects[i]}.png'
            image = pygame.image.load(path).convert_alpha()            
            x += random.randint(240, 560) # random between those added for next object
            self.obstacles.add(Obstacles(image, object_speed, x, 530))
            
        # PLAYER
        path = f'assets/player/dino_run_normal.png'
        image = pygame.image.load(path).convert_alpha()
        image_fixed = image.subsurface((0, 0, 128, 108)) # subsurface to get a image from sheet
        self.player.add(Player(image_fixed, 100, 530))
                        
            
    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    for item in self.player.sprites():
                        item.jump() # jump
            
            # BACKGROUND MOVEMENT
            self.background.update()
            for item in self.background.sprites():
                item.speed *= 1.001
                if item.check_disappeared():
                    item.x += (2 * item.rect.width)
                    item.rect.x = item.x
                    
            # OBSTACLE MOVEMENT
            self.obstacles.update()
            for item in self.obstacles.sprites():
                item.speed *= 1.001
                if item.check_disappeared():
                    item.x += 680 + random.randint(130, 720)
                    item.rect.x = item.x
                    
            # PLAYER MOVEMENT
            self.player.update()
            
            
            # draw on screen
            self.screen.fill((0,0,0))
            self.background.draw(self.screen)
            self.obstacles.draw(self.screen)
            self.player.draw(self.screen)
                        
            pygame.display.flip()
            self.clock.tick(60)
            
            


pygame.init()

dino_game = Dinogame()
dino_game.run_game()