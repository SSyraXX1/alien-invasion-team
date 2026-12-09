import os

import pygame


class Ship:
    """Oyunçunun idarə etdiyi gəmi."""

    def __init__(self, ai_settings, screen):
        self.screen = screen
        self.ai_settings = ai_settings

        # Gəmi şəklini yükləyib ölçüləndiririk
        base_dir = os.path.dirname(os.path.abspath(__file__))
        image_path = os.path.join(base_dir, "assets", "ship.png")
        size = (ai_settings.ship_width, ai_settings.ship_height)
        if os.path.exists(image_path):
            image = pygame.image.load(image_path).convert_alpha()
            self.image = pygame.transform.scale(image, size)
        else:
            # Şəkil yoxdursa, sadə üçbucaq çəkirik
            self.image = pygame.Surface(size, pygame.SRCALPHA)
            w, h = size
            pygame.draw.polygon(self.image, (40, 90, 200),
                                [(w // 2, 0), (0, h), (w, h)])

        self.rect = self.image.get_rect()
        self.screen_rect = screen.get_rect()

        # Gəmini ekranın alt mərkəzində yerləşdiririk
        self.rect.centerx = self.screen_rect.centerx
        self.rect.bottom = self.screen_rect.bottom

        # Hamar hərəkət üçün float mövqe
        self.center = float(self.rect.centerx)

        # Hərəkət bayraqları
        self.moving_right = False
        self.moving_left = False

        # Atəş vəziyyəti (Space basılıdırmı, növbəti atəşə neçə kadr qalıb)
        self.firing = False
        self.fire_cooldown = 0

    def update(self):
        """Bayraqlara görə gəmini hərəkət etdirir, ekrandan çıxmağa qoymur."""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.center += self.ai_settings.ship_speed_factor
        if self.moving_left and self.rect.left > 0:
            self.center -= self.ai_settings.ship_speed_factor

        self.rect.centerx = int(self.center)

    def blitme(self):
        """Gəmini ekrana çəkir."""
        self.screen.blit(self.image, self.rect)
