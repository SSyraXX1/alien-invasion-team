import os

import pygame
from pygame.sprite import Group

from settings import Settings
from ship import Ship
from scoreboard import Scoreboard
from menu import StartMenu
import game_functions as gf

# Faylların yolunu oyunun öz qovluğuna görə hesablayırıq,
# beləliklə oyun hansı qovluqdan işə salınsa da səslər tapılır
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_audio(ai_settings):
    """Fon musiqisini başladır və atəş səsini yükləyir (fayl yoxdursa, səssiz davam edir)."""
    shoot_sound = None
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("Səs sistemi işə düşmədi:", e)
        return None  # Səs kartı yoxdursa, oyun səssiz işləyir

    music_path = os.path.join(BASE_DIR, ai_settings.music_path)
    shoot_path = os.path.join(BASE_DIR, ai_settings.shoot_sound_path)

    if os.path.exists(music_path):
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.set_volume(ai_settings.music_volume)
        pygame.mixer.music.play(-1)  # -1 = sonsuz təkrar

    if os.path.exists(shoot_path):
        shoot_sound = pygame.mixer.Sound(shoot_path)
        shoot_sound.set_volume(ai_settings.sound_volume)
    else:
        print("Atəş səsi tapılmadı:", shoot_path)

    return shoot_sound


def load_background(ai_settings):
    """Fon şəklini yükləyib ekran ölçüsünə salır (şəkil yoxdursa, None)."""
    path = os.path.join(BASE_DIR, ai_settings.background_path)
    if not os.path.exists(path):
        print("Fon şəkli tapılmadı:", path)
        return None
    image = pygame.image.load(path).convert()
    return pygame.transform.scale(
        image, (ai_settings.screen_width, ai_settings.screen_height))


def run_game():
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height))
    pygame.display.set_caption(ai_settings.caption)

    # 60 FPS kilidi üçün saat
    clock = pygame.time.Clock()

    # Səs və fon şəkli
    ai_settings.shoot_sound = load_audio(ai_settings)
    ai_settings.bg_image = load_background(ai_settings)

    # Oyun obyektləri
    ship = Ship(ai_settings, screen)
    bullets = Group()
    aliens = Group()
    scoreboard = Scoreboard(ai_settings, screen)

    # Başlanğıc menyusu
    menu = StartMenu(ai_settings, screen, scoreboard)
    game_active = False

    # Əsas oyun dövrəsi
    while True:
        if not game_active:
            # Menyu: OYNA (və ya Enter/Space) basılana qədər burada qalırıq
            if menu.handle_events():
                game_active = True
                pygame.event.clear()       # menyudakı Space dərhal atəş açmasın
                ship.firing = False
            else:
                menu.draw(ship.image)
            clock.tick(ai_settings.fps)
            continue

        gf.check_events(ai_settings, screen, ship, bullets)
        ship.update()
        gf.update_firing(ai_settings, screen, ship, bullets)
        gf.update_bullets(bullets)
        gf.update_aliens(ai_settings, screen, ship, aliens, bullets, scoreboard)
        gf.update_screen(ai_settings, screen, ship, aliens, bullets, scoreboard)
        clock.tick(ai_settings.fps)


if __name__ == "__main__":
    run_game()
