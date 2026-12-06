import pygame, sys, random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def main(screen=None):
    pygame.init()
    if screen is None:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    WIDTH, HEIGHT = screen.get_size()
    clock = pygame.time.Clock()

    bg_y=0

    player_img = pygame.transform.scale2x(pygame.image.load(BASE_DIR / "image/player.png")).convert_alpha()
    enemy_img = pygame.transform.scale2x(pygame.image.load(BASE_DIR / "image/enemy.png")).convert_alpha()
    bg = pygame.transform.scale(pygame.image.load(BASE_DIR / "image/bg.png").convert(), (WIDTH, HEIGHT))

    pr, enemies, enemy_spawn_time = pygame.Rect(WIDTH // 2 - player_img.width // 2, HEIGHT - player_img.height, player_img.width, player_img.height), [[False, 0, 0] for _ in range(200)], 0
    hp = 10
    max_hp = 10
    hp_bar = pygame.Rect(20, 20, min(260, WIDTH - 40), 24)

    def setup():
        nonlocal pr, enemies, enemy_spawn_time, hp, bg_y
        pr = pygame.Rect(WIDTH // 2 - player_img.width // 2, HEIGHT - player_img.height, player_img.width, player_img.height)
        enemies = [[False, 0, 0] for _ in range(100)]
        enemy_spawn_time = 0
        hp = 10
        bg_y = 0

    running = True
    while running:
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        screen.blit(bg, (0, bg_y))
        screen.blit(bg, (0, bg_y-HEIGHT))

        enemy_spawn_time -= dt

        bg_y += dt * 300
        if bg_y > HEIGHT:
            bg_y = 0

        key = pygame.key.get_pressed()
        if key[pygame.K_RIGHT]:
            pr.x += dt*600

        if key[pygame.K_LEFT]:
            pr.x -= dt*600

        for i in range(len(enemies)):
            if enemies[i][0]:
                enemies[i][2] += dt*1200
                if enemies[i][2] > HEIGHT:
                    enemies[i][0] = False
                    continue
                if pr.colliderect(pygame.Rect(enemies[i][1], enemies[i][2], enemy_img.width, enemy_img.height)):
                    enemies[i][0] = False
                    hp -= 1
                    if hp == 0:
                        setup()
                        break
                screen.blit(enemy_img, (enemies[i][1], enemies[i][2]))
            else:
                if enemy_spawn_time < 0:
                    enemy_spawn_time = 0.1
                    enemies[i][0] = True
                    enemies[i][1] = random.randint(0, WIDTH - enemy_img.get_width())
                    enemies[i][2] = -enemy_img.get_height()

        screen.blit(player_img, pr.topleft)

        pygame.draw.rect(screen, (210, 45, 55), hp_bar)
        current_hp_width = round(hp_bar.width * max(0, min(hp, max_hp)) / max_hp)
        if current_hp_width:
            pygame.draw.rect(
                screen,
                (50, 205, 90),
                (hp_bar.x, hp_bar.y, current_hp_width, hp_bar.height),
            )
        pygame.draw.rect(screen, (25, 25, 30), hp_bar, 2)

        pygame.display.update()

if __name__ == "__main__":
    main()
