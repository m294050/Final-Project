import pygame
import sys
from background import Background
import time

class Dinogame:
    def __init__(self):
        self.screen = pygame.display.set_mode((640, 640))
        self.background = pygame.sprite.Group()        
        self.clock = pygame.time.Clock()
        self.counter = 0
        self.time_elapsed = 1
        
        # GET BACKGROUND FROM FILE
        for i in range(len(Background.layers)):
            path = f'assets/backgrounds/day/{Background.layers[i]}.png'
            image = pygame.image.load(path).convert_alpha()
            speed = Background.speeds[i]
            self.background.add(Background(image, speed, 0))
            self.background.add(Background(image, speed, image.get_width()))
                    
    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            # BACKGROUND MOVEMENT
            self.background.update()
            for item in self.background.sprites():
                item.speed * 1.1
                if item.check_disappeared():
                    item.x += (2 * item.rect.width)
                    item.rect.x = item.x
            
            self.screen.fill((0,0,0))
            self.background.draw(self.screen)
                        
            pygame.display.flip()
            self.clock.tick(60)
            
            


pygame.init()

dino_game = Dinogame()
dino_game.run_game()