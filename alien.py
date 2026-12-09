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

        # Şəkil varsa onu, yoxdursa sadə yaşıl yadplanetli çəkirik
        base_dir = os.path.dirname(os.path.abspath(__file__))
        image_path = os.path.join(base_dir, "assets", "alien.png")
        size = (ai_settings.alien_width, ai_settings.alien_height)
        if os.path.exists(image_path):
            image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(image, size)
        else:
            self.image = self._draw_default(size)

        # Yadplanetlini verilən x mövqeyində, ekranın lap yuxarısından başladırıq
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.bottom = 0

        # Hər yadplanetlinin öz təsadüfi sürəti var
        self.y = float(self.rect.y)
        self.speed = random.uniform(ai_settings.alien_speed_min,
                                    ai_settings.alien_speed_max)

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

