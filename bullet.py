import pygame
from pygame.sprite import Sprite


class Bullet(Sprite):
    """Gəminin atdığı güllə."""

    def __init__(self, ai_settings, screen, ship):
        super().__init__()
        self.screen = screen

        # Gülləni (0, 0)-da yaradıb gəminin üst mərkəzinə köçürürük
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width,
                                ai_settings.bullet_height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        # Hamar hərəkət üçün float mövqe
        self.y = float(self.rect.y)

        self.color = ai_settings.bullet_color
        self.speed_factor = ai_settings.bullet_speed_factor

    def update(self):
        """Gülləni yuxarı hərəkət etdirir."""
        self.y -= self.speed_factor
        self.rect.y = int(self.y)

    def draw_bullet(self):
        """Gülləni ekrana çəkir."""
        pygame.draw.rect(self.screen, self.color, self.rect)
