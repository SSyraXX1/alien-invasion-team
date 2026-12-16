import os

import pygame
from pygame.sprite import Sprite

BULLET_IMAGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "assets", "bullet.png")


class Bullet(Sprite):
    """Gəminin atdığı güllə."""

    _image_cache = None  # şəkil bir dəfə yüklənir, bütün güllələr onu paylaşır

    def __init__(self, ai_settings, screen, ship):
        super().__init__()
        self.screen = screen

        # Gülləni gəminin üst mərkəzinə köçürürük
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width,
                                ai_settings.bullet_height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top

        # Hamar hərəkət üçün float mövqe
        self.y = float(self.rect.y)

        self.color = ai_settings.bullet_color
        self.speed_factor = ai_settings.bullet_speed_factor
        self.image = self._load_image(self.rect.size)

    @classmethod
    def _load_image(cls, size):
        """assets/bullet.png varsa onu güllə ölçüsünə salır, yoxdursa None."""
        if cls._image_cache is None and os.path.exists(BULLET_IMAGE_PATH):
            image = pygame.image.load(BULLET_IMAGE_PATH).convert_alpha()
            cls._image_cache = pygame.transform.scale(image, size)
        return cls._image_cache

    def update(self):
        """Gülləni yuxarı hərəkət etdirir."""
        self.y -= self.speed_factor
        self.rect.y = int(self.y)

    def draw_bullet(self):
        """Gülləni ekrana çəkir: şəkil varsa piksel şəkil, yoxdursa üçbucaq."""
        if self.image:
            self.screen.blit(self.image, self.rect)
        else:
            r = self.rect
            points = [(r.centerx, r.top), (r.left, r.bottom), (r.right, r.bottom)]
            pygame.draw.polygon(self.screen, self.color, points)