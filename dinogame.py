import pygame
import sys
from settings import Settings
from background import Background

class Dinogame:
    def __init__(self):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.width, self.settings.height))
        self.background = pygame.sprite.Group()
        
    