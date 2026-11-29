import pygame
import sys
from background import *
from obstacles import *
from player import *
## from enemy import *
import time
import random

pygame.init()
pygame.display.set_caption("Dino Game")

# init
screen = pygame.display.set_mode((640, 640))
background = pygame.sprite.Group()        
clock = pygame.time.Clock()
obstacles = pygame.sprite.Group()
player = pygame.sprite.Group()

# start
def start_game():
    title = pygame.font.Font("daydream.otf", 100)
    text = title.render("Dino Game", True, (0,0,0))
    text_rect = text.get_rect()
    text_rect.center = (320, 280)

    subtitle = pygame.font.Font("daydream.otf", 25)
    subtext = subtitle.render("Press Spacebar to Begin", True, (0,0,0))
    subtext_rect = subtext.get_rect()
    subtext_rect.center = (320, 360)    
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return

        screen.fill((0, 255, 255))
        screen.blit(text, (text_rect))
        screen.blit(subtext, (subtext_rect))
        pygame.display.flip()
        clock.tick(60)
    
def play_game():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                for item in player.sprites():
                    item.jump() # jump
    
        # BACKGROUND MOVEMENT
        background.update()
        for item in background.sprites():
            item.speed *= 1.001
            if item.check_disappeared():
                item.x += (2 * item.rect.width)
                item.rect.x = item.x
                
        # OBSTACLE MOVEMENT
        obstacles.update()
        for item in obstacles.sprites():
            item.speed *= 1.001
            if item.check_disappeared():
                marker = 640
                for obstacle in obstacles.sprites():
                    if obstacle.rect.right > marker: # screen size
                        marker = obstacle.rect.right
                item.x += marker + random.randint(320, 580) # next obstacle spawns
                item.rect.x = item.x
                
        # PLAYER MOVEMENT AND DEATH
        player.update()
        if pygame.sprite.groupcollide(player, obstacles, False, False, pygame.sprite.collide_mask):
            # pygame.mixer.Sound.play(game_over_sound)
            return ## checks if the sprites hit each other
        
        # draw on screen
        screen.fill((0,0,0))
        background.draw(screen)
        obstacles.draw(screen)
        player.draw(screen)
        pygame.display.flip()
        clock.tick(60)

def end_game():
    exit_title = pygame.font.Font("daydream.otf", 100)
    exit_text = exit_title.render("Game Over :(", True, (0,0,0))
    exit_text_rect = exit_text.get_rect()
    exit_text_rect.center = (320, 280)

    exit_subtitle = pygame.font.Font("daydream.otf", 25)
    exit_subtext = exit_subtitle.render("Press Spacebar to Exit", True, (0,0,0))
    exit_subtext_rect = exit_subtext.get_rect()
    exit_subtext_rect.center = (320, 360)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                pygame.quit()
                sys.exit()

        screen.fill((255, 0, 0))
        screen.blit(exit_text, (exit_text_rect))
        screen.blit(exit_subtext, (exit_subtext_rect))
        pygame.display.flip()
        clock.tick(60)
        
def restart_game():
    background.empty()
    obstacles.empty()
    player.empty()

    # GET BACKGROUND FROM FILE
    for i in range(len(layers)):
        path = f'assets/backgrounds/day/{layers[i]}.png'
        image = pygame.image.load(path).convert_alpha()
        speed = speeds[i]
        background.add(Background(image, speed, 0))
        background.add(Background(image, speed, image.get_width()))

    # OBSTACLES
    x = 680 # off screen generation
    for i in range(len(objects)):
        path = f'assets/obstacles/{objects[i]}.png'
        image = pygame.image.load(path).convert_alpha()            
        obstacles.add(Obstacles(image, object_speed, x, 530))
        x += image.get_width() + random.randint(320, 580) # random between those added for next object

    # PLAYER
    path = f'assets/player/dino_run_normal.png'
    image = pygame.image.load(path).convert_alpha()
    image_fixed = image.subsurface((0, 0, 128, 108)) # subsurface to get a image from sheet
    player.add(Player(image_fixed, 100, 530))

start_game()
while True:
    restart_game()
    play_game()
    end_game()
