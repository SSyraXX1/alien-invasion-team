class Settings:
    """Alien Invasion oyununun bütün parametrlərini saxlayan sinif."""

    def __init__(self):
        # Ekran parametrləri
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        self.caption = "Alien Invasion"
        self.fps = 60

        # Gəmi parametrləri
        self.ship_speed_factor = 8
        self.ship_width = 120
        self.ship_height = 100

        # Güllə parametrləri
        self.bullet_speed_factor = 3
        self.bullet_width = 10
        self.bullet_height = 18
        self.bullet_color = (30, 110, 255)
        self.bullets_allowed = 3

        # Səs parametrləri
        self.music_path = "assets/background.mp3"
        self.shoot_sound_path = "assets/shoot.wav"
        self.music_volume = 0.4
        self.sound_volume = 0.6
