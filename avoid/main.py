import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((0, 0))
WIDTH, HEIGHT = screen.get_size()
clock = pygame.time.Clock()

player_img = pygame.transform.scale2x(pygame.image.load("image/player.png"))
enemy_img = pygame.transform.scale2x(pygame.image.load("image/enemy.png"))
bg = pygame.transform.scale(pygame.image.load("image/bg.png"), (1920, 1080))

pr, enemies, enemy_spawn_time = pygame.Rect(WIDTH // 2 - player_img.width // 2, HEIGHT - player_img.height, player_img.width, player_img.height), [[False, 0, 0] for _ in range(200)], 0
hp = 10

def setup():
    global pr, enemies, enemy_spawn_time, hp
    pr = pygame.Rect(WIDTH // 2 - player_img.width // 2, HEIGHT - player_img.height, player_img.width, player_img.height)
    enemies = [[False, 0, 0] for _ in range(100)]
    enemy_spawn_time = 0
    hp = 10

while 1:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

    screen.blit(bg, (0, 0))

    enemy_spawn_time -= dt

    key = pygame.key.get_pressed()
    if key[pygame.K_RIGHT]:
        pr.x += 10

    if key[pygame.K_LEFT]:
        pr.x -= 10

    for i in range(len(enemies)):
        if enemies[i][0]:
            enemies[i][2] += 20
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

    pygame.display.update()