import sys

import pygame

from bullet import Bullet


def fire_bullet(ai_settings, screen, ship, bullets):
    """Limit dolmayıbsa, yeni güllə atır."""
    if len(bullets) < ai_settings.bullets_allowed:
        bullets.add(Bullet(ai_settings, screen, ship))
        sound = getattr(ai_settings, "shoot_sound", None)
        if sound:
            sound.play()


def check_keydown_events(event, ai_settings, screen, ship, bullets):
    """Düymə basılanda."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_SPACE:
        fire_bullet(ai_settings, screen, ship, bullets)
    elif event.key == pygame.K_q:
        pygame.quit()
        sys.exit()


def check_keyup_events(event, ship):
    """Düymə buraxılanda."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    elif event.key == pygame.K_LEFT:
        ship.moving_left = False


def check_events(ai_settings, screen, ship, bullets):
    """Klaviatura və pəncərə hadisələrini yoxlayır."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            check_keydown_events(event, ai_settings, screen, ship, bullets)
        elif event.type == pygame.KEYUP:
            check_keyup_events(event, ship)


def update_bullets(bullets):
    """Güllələri hərəkət etdirir, ekrandan çıxanları silir."""
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)


def update_screen(ai_settings, screen, ship, bullets):
    """Ekranı yeniləyir."""
    screen.fill(ai_settings.bg_color)
    for bullet in bullets.sprites():
        bullet.draw_bullet()
    ship.blitme()
    pygame.display.flip()
