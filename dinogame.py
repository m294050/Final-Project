import pygame
import sys
from background import *
from obstacles import *
from player import *
## from enemy import *
import time
import random

pygame.display.set_caption("Dino Game")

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
     
    """
    def start_game(self):
        title = pygame.font.Font("orange juice 2.0.ttf", 100)
        text = title.render("Dino Game", True, (0,0,0))
        text_rect = text.get_rect()
        text_rect.center = (320, 280)

        subtitle = pygame.font.Font("orange juice 2.0.ttf", 25)
        subtext = subtitle.render("Press Spacebar to Begin", True, (0,0,0))
        subtext_rect = subtext.get_rect()
        subtext_rect.center = (320, 360)

        # Game Intro
        homescreen = True
        game = False
        overscreen = False
        while homescreen:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                homescreen = False
                game = True

        screen.fill((0, 255, 255))
        screen.blit(text, (text_rect))
        screen.blit(subtext, (subtext_rect))
            
    """            
            
    def run_game(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                    
                ### if 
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
            
            """
            for enemy in enemies:
                if enemy.rect.colliderect((hero.rect)): ## if this is true
                    if enemy.hit:
                        enemy.hit = False
                        enemy.hit_counter += 1
                        pygame.mixer.Sound.play(hit_sound)
                        if enemy.hit_counter == 1:
                            hit_list.append(enemy)
                        if len(hit_list) == len(enemies):
                            pygame.mixer.Sound.play(game_over_sound)
                            game = False
                            overscreen = True

                else:
                    enemy.hit = True   
            """
                        
            pygame.display.flip()
            self.clock.tick(60)
            
    """
    def end_game(self):
        exit_title = pygame.font.Font("orange juice 2.0.ttf", 100)
        exit_text = exit_title.render("Game Over :(", True, (0,0,0))
        exit_text_rect = exit_text.get_rect()
        exit_text_rect.center = (320, 280)

        exit_subtitle = pygame.font.Font("orange juice 2.0.ttf", 25)
        exit_subtext = exit_subtitle.render("Press Spacebar to Exit", True, (0,0,0))
        exit_subtext_rect = exit_subtext.get_rect()
        exit_subtext_rect.center = (320, 360)
        
    while overscreen:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            overscreen = False

    screen.fill((255, 0, 0))
    screen.blit(exit_text, (exit_text_rect))
    screen.blit(exit_subtext, (exit_subtext_rect))
    pygame.display.flip()

quit_game()

    """

pygame.init()

dino_game = Dinogame()
# dino_game.start_game()
dino_game.run_game()
# dino_game.end_game)()