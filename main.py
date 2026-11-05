import pygame
import sys

pygame.init()

clock = pygame.Clock()

TS = 64
WS = 10

screen  = pygame.display.set_mode((TS*WS, TS*WS))
background = pygame.image.load('assets/backgrounds/preview_day.png').convert()

running = True
while running:
    clock.tick(60)
    
    screen.blit(background, (0,0))
    pygame.display.flip()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

pygame.quit()
sys.exit()