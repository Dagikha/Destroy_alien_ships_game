class Settings():
    """A class to store all settings"""
    
    def __init__(self):
        """Initialize the game's settings"""
        #Screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (135, 206, 235)

        #Day/night settings
        self.day_color = (135, 206, 235)
        self.night_color = (25, 25, 112)
        self.day_night_interval = 60000  # ms between day/night switches
        self.day_night_transition = 3000  # ms to fade between colors
        
        #Ship settings
        self.ship_speed_factor = 1.5
        
        #Bullet settings
        self.bullet_speed_factor =1 
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3