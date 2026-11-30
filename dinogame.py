import pygame
import sys
from background import *
from obstacles import *
from player import *
from projectile import *
from turret import *
from game_stats import GameStats
from scoreboard import Scoreboard

import time
import random
import math
import json

pygame.init()
pygame.display.set_caption("Dino Game")

# init
screen = pygame.display.set_mode((640, 640))
background = pygame.sprite.Group()        
clock = pygame.time.Clock()
obstacles = pygame.sprite.Group()
player = pygame.sprite.Group()
projectiles = pygame.sprite.Group()
bullet = pygame.image.load('assets/player/bullet.png').convert_alpha()
turret = Turret((0, 0), 0, 0)
stats = GameStats()
sb = Scoreboard(screen, stats)

music = pygame.mixer.Sound('assets/music/bgm_flame.wav')
jump_sfx = pygame.mixer.Sound('assets/sfx/jump.wav')
shoot_sfx = pygame.mixer.Sound('assets/sfx/shoot_1.wav')
hit_sfx = pygame.mixer.Sound('assets/sfx/impact.wav')
game_over_sfx = pygame.mixer.Sound('assets/sfx/die.wav')

PROJECTILE_SPEED = 10

# start
def start_game():
    title_screen = pygame.image.load('assets/title/title_background.png').convert()
    text = pygame.image.load('assets/title/logo_apocalypse_dino.png').convert_alpha()
    text_rect = text.get_rect()
    text_rect.center = (320, 220)

    subtitle = pygame.font.Font('assets/fonts/DinoPixel-Regular.ttf', 25)
    subtext = subtitle.render("Press Spacebar to Begin", True, (0,0,0))
    subtext_rect = subtext.get_rect()
    subtext_rect.center = (320, 380)    
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return

        screen.blit(title_screen, (0, 0))
        screen.blit(text, (text_rect))
        screen.blit(subtext, (subtext_rect))
        pygame.display.flip()
        clock.tick(60)
    
def play_game():
    pygame.mixer.Sound.play(music, -1) # loop
    
    while True:
        for event in pygame.event.get():
            # quit key
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            # jump key
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                for item in player.sprites():
                    pygame.mixer.Sound.play(jump_sfx)
                    item.jump() # jump
            # shoot key
            if event.type == pygame.MOUSEBUTTONDOWN and len(projectiles) < 1:
                print('launch projectile')
                cursor_x, cursor_y = pygame.mouse.get_pos()
                angle = math.atan2(turret.rect.centery - cursor_y, cursor_x - turret.rect.centerx)
                vx = math.cos(angle)*PROJECTILE_SPEED
                vy = -1*math.sin(angle)*PROJECTILE_SPEED
                projectiles.add(Projectile(bullet, turret.rect.center, vx, vy))
                pygame.mixer.Sound.play(shoot_sfx)
                if len(projectiles) == 1:
                    print("max projectiles wait")
            turret.handle_event(event)

        # BACKGROUND MOVEMENT
        background.update()
        for item in background.sprites():
            item.speed *= 1.0002
            if item.check_disappeared():
                item.x += (2 * item.rect.width)
                item.rect.x = item.x
                
        # PROJECTILE MOVEMENT
        projectiles.update()
        for projectile in projectiles.sprites():
            for obstacle in obstacles.sprites():
                if projectile.rect.colliderect(obstacle.rect):
                    projectile.kill()
                    obstacle.x = - obstacle.rect.width
                    obstacle.rect.x = obstacle.x
                    stats.score += 100
                    pygame.mixer.Sound.play(hit_sfx) 
                    break
                
        # OBSTACLE MOVEMENT
        obstacles.update()
        for item in obstacles.sprites():
            item.speed *= 1.0002
            if item.check_disappeared():
                marker = 640
                for obstacle in obstacles.sprites():
                    if obstacle.rect.right > marker: # screen size
                        marker = obstacle.rect.right
                item.x = marker + random.randint(320, 580) # next obstacle spawns
                item.rect.x = item.x
                
        # PLAYER MOVEMENT AND DEATH
        player.update()
        for body in player.sprites(): # attach gun to dino
            turret.update((body.rect.centerx + 25, body.rect.centery + 10))
            # object 1, object 2, delete, delete, collide_mask (for better collisions. not rect)
        if pygame.sprite.groupcollide(player, obstacles, False, False, pygame.sprite.collide_mask):
            pygame.mixer.Sound.stop(music)
            pygame.mixer.Sound.play(game_over_sfx)
            return ## checks if the sprites hit each other
        stats.score +=1
        sb.prep_score()
        
        # draw on screen
        screen.fill((0,0,0))
        background.draw(screen)
        obstacles.draw(screen)
        player.draw(screen)
        turret.draw(screen)
        projectiles.draw(screen)
        sb.show_score()
        pygame.display.flip()
        clock.tick(60)

def end_game():
    end_screen = pygame.image.load('assets/title/title_background.png').convert()
    
    high_score = get_stored_high_score()
    if stats.score > high_score:
        high_score = stats.score
        save_high_score(high_score)
    
    exit_title = pygame.font.Font('assets/fonts/DinoPixel-Regular.ttf', 50)
    exit_text = exit_title.render("Game Over :(", True, (0,0,0))
    exit_text_rect = exit_text.get_rect()
    exit_text_rect.center = (320, 200)
    
    score_title = pygame.font.Font('assets/fonts/DinoPixel-Regular.ttf', 35)
    score_text = score_title.render(f"Score: {stats.score}", True, (0,0,0))
    score_text_rect = score_text.get_rect()
    score_text_rect.center = (320, 260)
    
    high_score_title = pygame.font.Font('assets/fonts/DinoPixel-Regular.ttf', 35)
    high_score_text = high_score_title.render(f"High Score: {high_score}", True, (0,0,0))
    high_score_text_rect = high_score_text.get_rect()
    high_score_text_rect.center = (320, 320)

    exit_subtitle = pygame.font.Font('assets/fonts/DinoPixel-Regular.ttf', 20)
    exit_subtext = exit_subtitle.render("Press G to restart or Spacebar to Exit", True, (0,0,0))
    exit_subtext_rect = exit_subtext.get_rect()
    exit_subtext_rect.center = (320, 380)
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_g:
                return

        screen.blit(end_screen, (0, 0))
        screen.blit(exit_text, (exit_text_rect))
        screen.blit(score_text, (score_text_rect))
        screen.blit(high_score_text, (high_score_text_rect))
        screen.blit(exit_subtext, (exit_subtext_rect))
        pygame.display.flip()
        clock.tick(60)

def get_stored_high_score():
    filename = 'high_score.json'
    try:
        with open(filename) as f_obj:
            high_score = json.load(f_obj)
    except FileNotFoundError:
        return 0 # no score so put in 0
    else:
        return high_score

def save_high_score(high_score):
    filename = 'high_score.json'
    with open(filename, 'w') as f_obj: # open high_score.json
        json.dump(high_score, f_obj) # write in highscore.json
        
def restart_game():
    background.empty()
    obstacles.empty()
    player.empty()
    projectiles.empty()
    
    stats.reset_stats()
    sb.prep_score()

    # GET BACKGROUND FROM FILE
    for i in range(len(layers)):
        path = f'assets/backgrounds/{layers[i]}.png'
        image = pygame.image.load(path).convert_alpha()
        speed = speeds[i]
        background.add(Background(image, speed, 0))
        background.add(Background(image, speed, image.get_width()))

    # OBSTACLES
    x = 680 # off screen generation
    for i in range(len(objects)):
        path = f'assets/obstacles/{objects[i]}.png'
        image = pygame.image.load(path).convert_alpha()
        if objects[i] == 'hanging_vines':
            y = 450 # roof
        else:
            y = 530 # floor
            
        obstacles.add(Obstacles(image, object_speed, x, y))
        x += image.get_width() + random.randint(320, 580) # random between those added for next object
 
    # PLAYER RUN
    path = f'assets/player/dino_run_normal.png'
    sheet = pygame.image.load(path).convert_alpha()
    frames = []
    for i in range(4):
        frame = sheet.subsurface((i * 128, 0, 128, 108)) # cut through each dino on the sheet
        frames.append(frame)
        
    # PLAYER JUMP
    path = f'assets/player/dino_jump_normal.png'
    sheet = pygame.image.load(path).convert_alpha()
    jumping_frames = []
    for i in range(2):
        frame = sheet.subsurface((i * 128, 0, 128, 108))
        jumping_frames.append(frame)
    player.add(Player(frames, jumping_frames, 100, 530))    
    
start_game()
while True:
    restart_game()
    play_game()
    end_game()
