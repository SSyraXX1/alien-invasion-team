import os

import pygame

# Rekord oyunun öz qovluğunda saxlanılır ki, oyunu bağlayıb açanda da qalsın
HIGH_SCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "high_score.txt")


class Scoreboard:
    """Vurulanları (yuxarı solda) və rekordu (yuxarı sağda) göstərir."""

    def __init__(self, ai_settings, screen):
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.font = pygame.font.SysFont(None, ai_settings.score_font_size)
        self.kills = 0
        self.high_score = self.load_high_score()

    def load_high_score(self):
        """Faylda saxlanmış rekordu oxuyur (fayl yoxdursa, 0)."""
        try:
            with open(HIGH_SCORE_FILE) as f:
                return int(f.read().strip() or 0)
        except (OSError, ValueError):
            return 0

    def save_high_score(self):
        try:
            with open(HIGH_SCORE_FILE, "w") as f:
                f.write(str(self.high_score))
        except OSError:
            pass  # Yaza bilməsə də oyun davam edir

    def add_kills(self, count):
        """Vurulanları sayır; rekord keçiləndə rekord dərhal yenilənir."""
        self.kills += count
        if self.kills > self.high_score:
            self.high_score = self.kills

    def end_round(self):
        """Gəmi uduzanda: bu raundun sayı dayanır, rekord saxlanır, yeni raund 0-dan başlayır."""
        self.save_high_score()
        self.kills = 0

    def wave_size_bonus(self):
        """Hər 15 vurulan yadplanetliyə görə dalğaya +1 yadplanetli."""
        return self.kills // self.ai_settings.kills_per_extra_alien

    def draw(self):
        color = self.ai_settings.score_color

        kills_image = self.font.render(f"Vurulan: {self.kills}", True, color)
        self.screen.blit(kills_image, (20, 15))

        record_image = self.font.render(f"Rekord: {self.high_score}", True, color)
        record_rect = record_image.get_rect()
        record_rect.right = self.screen_rect.right - 20
        record_rect.top = 15
        self.screen.blit(record_image, record_rect)
