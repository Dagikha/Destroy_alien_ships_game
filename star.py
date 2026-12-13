import pygame
import random
from pygame.sprite import Sprite

class Star(Sprite):
    FADE_TIME = 1000
    
    def __init__(self, ai_settings, screen):
        super().__init__()
        self.screen = screen
        self.ai_setting = ai_settings
        star = pygame.image.load("image/star_small.bmp").convert_alpha()
        
        self.image = star
        