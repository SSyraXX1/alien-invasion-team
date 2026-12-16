import os
import random

import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Ekranın yuxarısından aşağı düşən yadplanetli."""

    def __init__(self, ai_settings, screen, x):
        super().__init__()
        self.screen = screen
        self.screen_rect = screen.get_rect()

        # Piksel şəkillərdən (alien1-3.png) birini təsadüfi seçirik;
        # heç biri yoxdursa, sadə yaşıl yadplanetli çəkirik
        size = (ai_settings.alien_width, ai_settings.alien_height)
        images = Alien._load_images(size)
        self.image = random.choice(images) if images else self._draw_default(size)

        # Yadplanetlini verilən x mövqeyində, ekranın lap yuxarısından başladırıq
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.bottom = 0

        # Hər yadplanetlinin öz təsadüfi sürəti var
        self.y = float(self.rect.y)
        self.speed = random.uniform(ai_settings.alien_speed_min,
                                    ai_settings.alien_speed_max)

    _images_cache = None  # şəkillər bir dəfə yüklənir, bütün yadplanetlilər paylaşır

    @classmethod
    def _load_images(cls, size):
        """assets/alien1.png, alien2.png, alien3.png (və ya alien.png) şəkillərini yükləyir."""
        if cls._images_cache is None:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            names = ["alien1.png", "alien2.png", "alien3.png", "alien.png"]
            cls._images_cache = []
            for name in names:
                path = os.path.join(base_dir, "assets", name)
                if os.path.exists(path):
                    image = pygame.image.load(path).convert_alpha()
                    cls._images_cache.append(pygame.transform.scale(image, size))
        return cls._images_cache

    @staticmethod
    def _draw_default(size):
        """Şəkil olmayanda yaşıl gövdə, iki göz və iki antenna çəkir."""
        w, h = size
        surf = pygame.Surface(size, pygame.SRCALPHA)
        green = (60, 190, 80)
        pygame.draw.ellipse(surf, green, (0, h * 0.25, w, h * 0.75))
        pygame.draw.line(surf, green, (w * 0.3, h * 0.35), (w * 0.2, 0), 3)
        pygame.draw.line(surf, green, (w * 0.7, h * 0.35), (w * 0.8, 0), 3)
        for ex in (w * 0.33, w * 0.67):
            pygame.draw.circle(surf, (255, 255, 255), (int(ex), int(h * 0.58)), max(3, w // 9))
            pygame.draw.circle(surf, (0, 0, 0), (int(ex), int(h * 0.6)), max(2, w // 20))
        return surf

    def update(self):
        """Yadplanetlini aşağı hərəkət etdirir."""
        self.y += self.speed
        self.rect.y = int(self.y)

    def reached_bottom(self):
        """Ekranın aşağısına çatıbmı?"""
        return self.rect.bottom >= self.screen_rect.bottom