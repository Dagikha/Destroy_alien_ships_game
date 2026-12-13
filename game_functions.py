import sys
import pygame

from bullet import Bullet
from alien import Alien

def check_events(ai_settings, screen, ship, bullets):
    """Respond to keypresses and mouse events."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    
        elif event.type == pygame.KEYDOWN:
            check_keydown_events(event, ai_settings, screen, ship, bullets)
        elif event.type == pygame.KEYUP:
            check_keyup_events(event, ship)

def check_keydown_events(event, ai_settings, screen, ship, bullets):
    #Response to keypress
    
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_UP:
        ship.moving_up = True
    elif event.key == pygame.K_DOWN:
        ship.moving_down = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings, screen, ship, bullets)
    elif event.key == pygame.K_q:
        sys.exit()

            
def check_keyup_events(event, ship):
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_RIGHT:
            ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            ship.moving_left = False
        elif event.key == pygame.K_UP:
            ship.moving_up = False
        elif event.key == pygame.K_DOWN:
            ship.moving_down = False



    
    
            
def get_bg_color(ai_settings):
    """Return the background color, switching between day and night every interval."""
    ticks = pygame.time.get_ticks()
    phase = ticks // ai_settings.day_night_interval
    if phase % 2 == 0:
        from_color, to_color = ai_settings.night_color, ai_settings.day_color
    else:
        from_color, to_color = ai_settings.day_color, ai_settings.night_color

    # The game starts in daytime with no fade.
    if phase == 0:
        return to_color

    # Fade from the previous color to the new one at the start of each phase.
    elapsed = ticks % ai_settings.day_night_interval
    t = min(elapsed / ai_settings.day_night_transition, 1)
    return tuple(int(a + (b - a) * t) for a, b in zip(from_color, to_color))

def update_screen(ai_settings, screen, ship, aliens, bullets):
    """Update images on the screen and flip to the new screen."""
    # Redraw the screen each loop pass
    ai_settings.bg_color = get_bg_color(ai_settings)
    screen.fill(ai_settings.bg_color)
    ship.blitme()
    # alien.blitme()
    aliens.draw(screen)
    
    #Refraw all bulletts behind ship and aliens.
    for bullet in bullets.sprites():
        bullet.draw_bullet()
    
    #make the most recently drawn screen visible.
    pygame.display.flip()

def fire_bullet(ai_settings, screen, ship, bullets):
    """Fire a bullet if the limit not reached yet"""
    # Create a new bullet and add it to the bullets group.
    if len(bullets) < ai_settings.bullets_allowed:
        new_bullet = Bullet(ai_settings, screen, ship)
        bullets.add(new_bullet)

def update_bullets(bullets):
    """Update position of bullets and get rid of bullets."""
    #Update bullet position
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
    print(len(bullets))
    
def get_number_aliens_x(ai_settings, alien_width):
    """Determine the number of aliens taht fit in a row"""
    available_space_x = ai_settings.screen_width - 2 * alien_width
    number_aliens_x = int(available_space_x / (2 * alien_width))
    return number_aliens_x
    
def create_alien(ai_settings, screen, aliens, alien_number, row_number):
    """Create an alien and place it in the row"""
    alien = Alien(ai_settings, screen)
    alien_width = alien.rect.width
    alien.x = alien_width + 2 * alien_width * alien_number
    alien.rect.x = alien.x
    alien.rect.y = alien.rect.height + 2 * alien.rect.height * row_number
    aliens.add(alien)

    
def create_fleet(ai_settings, screen, ship, aliens):
    #Create a full fleet
    
    #Spacing between each alien is equal to one alien width
    alien = Alien(ai_settings, screen)
    alien_width = alien.rect.width
    
    number_aliens_x = get_number_aliens_x(ai_settings, alien_width)
    number_rows = get_number_rows(ai_settings, ship.rect.height, alien.rect.height)
    
    #Create the first row of aliens.
    for row_number in range(number_rows):
        for alien_number in range(number_aliens_x):
            create_alien(ai_settings, screen, aliens, alien_number, row_number)

def get_number_rows(ai_settings, ship_height, alien_height):
    """Determine the number of rows of aliens that fit on the screen"""
    available_space_y = (ai_settings.screen_height - (3 * alien_height) - ship_height)
    number_rows = int(available_space_y / (2 * alien_height))
    return number_rows


    

    