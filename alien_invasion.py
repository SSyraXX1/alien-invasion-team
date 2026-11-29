import os

import pygame
from pygame.sprite import Group

from settings import Settings
from ship import Ship
import game_functions as gf


def load_audio(ai_settings):
    """Fon musiqisini başladır və atəş səsini yükləyir (fayl yoxdursa, səssiz davam edir)."""
    shoot_sound = None
    try:
        pygame.mixer.init()
    except pygame.error:
        return None  # Səs kartı yoxdursa, oyun səssiz işləyir

    if os.path.exists(ai_settings.music_path):
        pygame.mixer.music.load(ai_settings.music_path)
        pygame.mixer.music.set_volume(ai_settings.music_volume)
        pygame.mixer.music.play(-1)  # -1 = sonsuz təkrar

    if os.path.exists(ai_settings.shoot_sound_path):
        shoot_sound = pygame.mixer.Sound(ai_settings.shoot_sound_path)
        shoot_sound.set_volume(ai_settings.sound_volume)

    return shoot_sound


def run_game():
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption(ai_settings.caption)

    # 60 FPS kilidi üçün saat
    clock = pygame.time.Clock()

    # Səs
    ai_settings.shoot_sound = load_audio(ai_settings)

    # Oyun obyektləri
    ship = Ship(ai_settings, screen)
    bullets = Group()

    # Əsas oyun dövrəsi
    while True:
        gf.check_events(ai_settings, screen, ship, bullets)
        ship.update()
        gf.update_bullets(bullets)
        gf.update_screen(ai_settings, screen, ship, bullets)
        clock.tick(ai_settings.fps)


if __name__ == "__main__":
    run_game()
