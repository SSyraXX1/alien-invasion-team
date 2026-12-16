import math
import sys

import pygame

# Rənglər oyunun piksel dizaynı ilə eynidir (gəmi və güllələrdəki neon qırmızı)
NEON_RED = (255, 36, 72)
DARK_RED = (120, 8, 32)
GUNMETAL = (40, 44, 58)
TEXT = (225, 228, 240)
DIM_TEXT = (150, 155, 180)

STORY = [
    "2187-ci il. Qara dəliyin içindən naməlum yadplanetli məxluqlar çıxdı.",
    "Bəşəriyyətin son müdafiə gəmisi "Crimson Hawk" onları dayandırmalıdır.",
    "Hər dalğa əvvəlkindən güclüdür. Sən nə qədər dayana bilərsən?",
]
CONTROLS = "← →  hərəkət     Space  atəş     Shift  turbo     Q  çıxış"


def _font(size, bold=False):
    # Arial/Segoe UI Azərbaycan hərflərini (ə, ş, ğ) düzgün göstərir
    return pygame.font.SysFont("arial,segoeui,dejavusans", size, bold=bold)


class StartMenu:
    """Oyunun başlanğıc menyusu: ad, qısa hekayə, OYNA düyməsi."""

    def __init__(self, ai_settings, screen, scoreboard):
        self.ai_settings = ai_settings
        self.screen = screen
        self.scoreboard = scoreboard
        self.screen_rect = screen.get_rect()
        self.frame = 0

        self.title_font = _font(96, bold=True)
        self.story_font = _font(26)
        self.button_font = _font(44, bold=True)
        self.small_font = _font(22)

        # OYNA düyməsi ekranın aşağı hissəsində, ortada
        self.button_rect = pygame.Rect(0, 0, 280, 76)
        self.button_rect.center = (self.screen_rect.centerx, 600)

        # Fonun üstünə yarımşəffaf tünd qat - yazılar oxunaqlı olsun
        self.overlay = pygame.Surface(self.screen_rect.size, pygame.SRCALPHA)
        self.overlay.fill((5, 5, 15, 150))

    def handle_events(self):
        """Hadisələri yoxlayır. Oyun başlamalıdırsa True qaytarır."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    return True
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.button_rect.collidepoint(event.pos):
                    return True
        return False

    def _blit_center(self, image, center_y):
        rect = image.get_rect(center=(self.screen_rect.centerx, center_y))
        self.screen.blit(image, rect)

    def draw(self, ship_image=None):
        self.frame += 1
        bg = getattr(self.ai_settings, "bg_image", None)
        if bg:
            self.screen.blit(bg, (0, 0))
        else:
            self.screen.fill((10, 10, 22))
        self.screen.blit(self.overlay, (0, 0))

        # Başlıq: neon qırmızı, altında tünd qırmızı "piksel kölgə"
        title = "ALIEN INVASION"
        shadow = self.title_font.render(title, True, DARK_RED)
        main = self.title_font.render(title, True, NEON_RED)
        rect = main.get_rect(center=(self.screen_rect.centerx, 150))
        self.screen.blit(shadow, rect.move(6, 6))
        self.screen.blit(main, rect)

        # Qısa hekayə
        for i, line in enumerate(STORY):
            self._blit_center(self.story_font.render(line, True, TEXT), 255 + i * 36)

        # Ortada yavaşca yuxarı-aşağı üzən gəmi
        if ship_image:
            bob = int(math.sin(self.frame / 20) * 8)
            self._blit_center(ship_image, 440 + bob)

        # OYNA düyməsi: üstünə gələndə neon qırmızı ilə dolur
        hover = self.button_rect.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(self.screen, NEON_RED if hover else GUNMETAL, self.button_rect)
        pygame.draw.rect(self.screen, NEON_RED, self.button_rect, 4)
        label = self.button_font.render("OYNA", True, (255, 255, 255) if hover else NEON_RED)
        self.screen.blit(label, label.get_rect(center=self.button_rect.center))

        # Yanıb-sönən ipucu, idarəetmə və rekord
        if (self.frame // 30) % 2 == 0:
            self._blit_center(self.small_font.render(
                "və ya Enter / Space bas", True, DIM_TEXT), 672)
        self._blit_center(self.small_font.render(CONTROLS, True, DIM_TEXT), 740)
        record = self.small_font.render(f"Rekord: {self.scoreboard.high_score}", True, NEON_RED)
        self.screen.blit(record, record.get_rect(topright=(self.screen_rect.right - 20, 15)))

        pygame.display.flip()
