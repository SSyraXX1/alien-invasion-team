class Settings:
    """Alien Invasion oyununun bütün parametrlərini saxlayan sinif."""

    def __init__(self):
        # Ekran parametrləri
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)          # şəkil tapılmasa istifadə olunur
        self.background_path = "assets/background.png"
        self.caption = "Alien Invasion"
        self.fps = 60

        # Gəmi parametrləri
        self.ship_speed_factor = 10
        self.ship_width = 100
        self.ship_height = 75

        # Güllə parametrləri
        self.bullet_speed_factor = 3
        self.bullet_width = 10
        self.bullet_height = 18
        self.bullet_color = (30, 110, 255)
        self.bullets_allowed = 3
        self.fire_cooldown_frames = 12   # Space basılı olanda iki atəş arası kadr sayı

        # Turbo rejimi (Shift basılı saxlananda)
        self.turbo_multiplier = 2        # 2 dəfə tez atəş, 2 dəfə çox güllə

        # Yadplanetli parametrləri
        self.alien_width = 60
        self.alien_height = 44
        self.alien_speed_min = 1.0       # ən yavaş düşmə sürəti
        self.alien_speed_max = 2.2       # ən sürətli düşmə sürəti
        self.aliens_per_wave_min = 2     # hər dalğada ən az 2
        self.aliens_per_wave_max = 3     # hər dalğada ən çox 3
        self.kills_per_extra_alien = 15  # hər 15 vurulandan sonra dalğaya +1 yadplanetli
        self.max_aliens_on_screen = 6    # eyni anda ən çox 6 yadplanetli

        # Sayğac parametrləri
        self.score_font_size = 44
        self.score_color = (255, 255, 255)

        # Səs parametrləri
        self.music_path = "assets/background.wav"
        self.shoot_sound_path = "assets/shoot.wav"
        self.music_volume = 0.6
        self.sound_volume = 0.3
