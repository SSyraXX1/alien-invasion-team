import random
import sys

import pygame

from alien import Alien
from bullet import Bullet


def is_turbo():
    """Shift (sol və ya sağ) basılı saxlanırsa, turbo rejimi aktivdir."""
    return bool(pygame.key.get_mods() & pygame.KMOD_SHIFT)


def fire_bullet(ai_settings, screen, ship, bullets):
    """Yeni güllə yaradır və atəş səsini çalır."""
    bullets.add(Bullet(ai_settings, screen, ship))
    sound = getattr(ai_settings, "shoot_sound", None)
    if sound:
        sound.play()


def try_fire(ai_settings, screen, ship, bullets):
    """Gözləmə vaxtı bitibsə və limit dolmayıbsa, atəş açır.
    Turbo rejimində limit 2 dəfə böyük, gözləmə 2 dəfə qısa olur."""
    if ship.fire_cooldown > 0:
        return

    multiplier = ai_settings.turbo_multiplier if is_turbo() else 1
    if len(bullets) >= ai_settings.bullets_allowed * multiplier:
        return

    fire_bullet(ai_settings, screen, ship, bullets)
    ship.fire_cooldown = max(1, ai_settings.fire_cooldown_frames // multiplier)


def update_firing(ai_settings, screen, ship, bullets):
    """Hər kadr çağırılır: Space basılı saxlananda avtomatik atəş."""
    if ship.fire_cooldown > 0:
        ship.fire_cooldown -= 1
    if ship.firing:
        try_fire(ai_settings, screen, ship, bullets)


def check_keydown_events(event, ai_settings, screen, ship, bullets):
    """Düymə basılanda."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = True
    elif event.key == pygame.K_LEFT:
        ship.moving_left = True
    elif event.key == pygame.K_SPACE:
        ship.firing = True
        try_fire(ai_settings, screen, ship, bullets)  # qısa basışda da dərhal atsın
    elif event.key == pygame.K_q:
        pygame.quit()
        sys.exit()


def check_keyup_events(event, ship):
    """Düymə buraxılanda."""
    if event.key == pygame.K_RIGHT:
        ship.moving_right = False
    elif event.key == pygame.K_LEFT:
        ship.moving_left = False
    elif event.key == pygame.K_SPACE:
        ship.firing = False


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


def create_wave(ai_settings, screen, aliens, scoreboard):
    """Ekranın yuxarısında yeni dalğa yaradır: əvvəlcə 2-3 yadplanetli,
    hər 15 vurulandan sonra +1, amma ən çox 6.
    Ekranı bərabər zolaqlara bölüb hər yadplanetlini ayrı zolağa qoyuruq ki, üst-üstə düşməsinlər."""
    count = random.randint(ai_settings.aliens_per_wave_min,
                           ai_settings.aliens_per_wave_max)
    count += scoreboard.wave_size_bonus()
    count = min(count, ai_settings.max_aliens_on_screen)
    lane_width = ai_settings.screen_width // count
    for lane in range(count):
        max_offset = max(0, lane_width - ai_settings.alien_width)
        x = lane * lane_width + random.randint(0, max_offset)
        aliens.add(Alien(ai_settings, screen, x))


def reset_round(ship, aliens, bullets, scoreboard):
    """Gəmi uduzanda: sayğacı dayandırır (rekord saxlanır), ekranı təmizləyir,
    gəmini mərkəzə qaytarır, qısa fasilə verir."""
    scoreboard.end_round()
    aliens.empty()
    bullets.empty()
    ship.center = float(ship.screen_rect.centerx)
    ship.rect.centerx = int(ship.center)
    pygame.time.wait(500)


def update_aliens(ai_settings, screen, ship, aliens, bullets, scoreboard):
    """Yadplanetliləri hərəkət etdirir, toqquşmaları yoxlayır, lazım olanda yeni dalğa yaradır."""
    aliens.update()

    # Güllə yadplanetliyə dəydi: hər ikisi yox olur
    collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
    for hit_aliens in collisions.values():
        scoreboard.add_kills(len(hit_aliens))

    # Yadplanetli gəmiyə toxundu və ya ekranın aşağısına çatdı: raund yenidən başlayır
    if pygame.sprite.spritecollideany(ship, aliens) or \
            any(alien.reached_bottom() for alien in aliens.sprites()):
        reset_round(ship, aliens, bullets, scoreboard)

    # Ekranda yadplanetli qalmayıbsa, yeni dalğa gəlir
    if len(aliens) == 0:
        create_wave(ai_settings, screen, aliens, scoreboard)


def update_screen(ai_settings, screen, ship, aliens, bullets, scoreboard):
    """Ekranı yeniləyir."""
    bg_image = getattr(ai_settings, "bg_image", None)
    if bg_image:
        screen.blit(bg_image, (0, 0))
    else:
        screen.fill(ai_settings.bg_color)
    for bullet in bullets.sprites():
        bullet.draw_bullet()
    ship.blitme()
    aliens.draw(screen)
    scoreboard.draw()
    pygame.display.flip()
