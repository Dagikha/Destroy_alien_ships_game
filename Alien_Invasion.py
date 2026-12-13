import pygame
from pygame.sprite import Group

from settings import Settings
from ship import Ship
# from alien import Alien
import game_functions as gf 

def run_game():
    # Create a screen object in Initialize game
    pygame.init()
    
    ai_settings = Settings()
    screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height))
    
    
    pygame.display.set_caption("Alien Invasion")
    
    #Make a ship.
    ship = Ship(ai_settings, screen)
    
    #Make a group to store bullets , a group of aliens
    bullets = Group()
    aliens = Group()
    
    #Aliennnn
    # alien = Alien(ai_settings, screen)
    
    #Create teh fleet of aliens.
    gf.create_fleet(ai_settings, screen, ship, aliens)
    
    #Start the main loop 
    while True:
        #Watch for keyboard and mouse events.
        gf.check_events(ai_settings, screen, ship, bullets)
        ship.update()
        bullets.update()
        
        # Get rid of bullets that have disappeared.
        gf.update_bullets(bullets)
        
        gf.update_screen(ai_settings, screen, ship, aliens, bullets)
        
run_game()