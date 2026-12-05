import pygame
import sys
import random
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def main(screen=None):
    pygame.init()

    if screen is None:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    WIDTH, HEIGHT = screen.get_size()
    clock = pygame.time.Clock()

    bx, by = WIDTH / 2, HEIGHT / 4 * 3
    ball_size = 25
    ball = pygame.image.load(BASE_DIR / "image/ball.png").convert_alpha()

    px, py = WIDTH / 2, HEIGHT / 8 * 7
    bat_size = (50, 10)
    bat = pygame.transform.scale2x(pygame.image.load(BASE_DIR / "image/bat.png")).convert_alpha()

    blocks = [[True] * 10 for _ in range(10)]
    block_size = (WIDTH / 22, HEIGHT / 44)
    block_gap = (WIDTH / 121, 0)
    block = pygame.transform.scale(pygame.image.load(BASE_DIR / "image/brick.png").convert_alpha(), (block_size[0] * 2, block_size[1] * 2))

    bg = pygame.image.load(BASE_DIR / "image/bg.png").convert_alpha()
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

    angle = random.random() * math.pi / 2 + math.pi

    speed = 14
    dx = math.cos(angle) * speed
    dy = math.sin(angle) * speed

    game_over = False
    clear = False


    def reset_ball():
        nonlocal bx, by, dx, dy

        bx = WIDTH / 2
        by = HEIGHT / 4 * 3

        angle = random.random() * math.pi / 2 + math.pi
        dx = math.cos(angle) * speed
        dy = math.sin(angle) * speed


    running = True
    while running:
        dt = clock.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                if event.key == pygame.K_r and (game_over or clear):
                    blocks = [[True] * 10 for _ in range(10)]
                    game_over = False
                    clear = False
                    px = WIDTH / 2
                    reset_ball()

        key = pygame.key.get_pressed()

        if not game_over and not clear:

            if key[pygame.K_LEFT]:
                px -= 16

            if key[pygame.K_RIGHT]:
                px += 16

            px = max(bat_size[0], min(WIDTH - bat_size[0], px))

            bx += dx
            by += dy

            if bx - ball_size / 2 <= 0:
                bx = ball_size / 2
                dx *= -1

            elif bx + ball_size / 2 >= WIDTH:
                bx = WIDTH - ball_size / 2
                dx *= -1

            if by - ball_size / 2 <= 0:
                by = ball_size / 2
                dy *= -1

            ball_rect = pygame.Rect(
                bx - ball_size / 2,
                by - ball_size / 2,
                ball_size,
                ball_size
            )

            bat_rect = pygame.Rect(
                px - bat_size[0],
                py - bat_size[1],
                bat_size[0] * 2,
                bat_size[1] * 2
            )

            if ball_rect.colliderect(bat_rect) and dy > 0:
                by = py - bat_size[1] - ball_size / 2
                dy *= -1

                hit_pos = (bx - px) / bat_size[0]

                dx = hit_pos * speed

                if abs(dx) < 1:
                    dx = 1 if dx >= 0 else -1

                current_speed = math.sqrt(dx ** 2 + dy ** 2)

                dx *= speed / current_speed
                dy *= speed / current_speed

            block_width = block_size[0] * 2
            block_height = block_size[1] * 2

            start_x = WIDTH / 2 - (10 * block_width + 9 * block_gap[0]) / 2
            start_y = HEIGHT / 10

            for row in range(10):
                for col in range(10):

                    if not blocks[row][col]:
                        continue

                    x = start_x + col * (block_width + block_gap[0])
                    y = start_y + row * (block_height + 5)

                    block_rect = pygame.Rect(
                        x,
                        y,
                        block_width,
                        block_height
                    )

                    if ball_rect.colliderect(block_rect):

                        blocks[row][col] = False

                        overlap_x = min(
                            ball_rect.right - block_rect.left,
                            block_rect.right - ball_rect.left
                        )

                        overlap_y = min(
                            ball_rect.bottom - block_rect.top,
                            block_rect.bottom - ball_rect.top
                        )

                        if overlap_x < overlap_y:
                            dx *= -1
                        else:
                            dy *= -1

                        break

                else:
                    continue

                break

            if by - ball_size / 2 > HEIGHT:
                game_over = True

            if not any(any(row) for row in blocks):
                clear = True

        screen.blit(bg, (0, 0))

        block_width = block_size[0] * 2
        block_height = block_size[1] * 2

        start_x = WIDTH / 2 - (10 * block_width + 9 * block_gap[0]) / 2
        start_y = HEIGHT / 10

        for row in range(10):
            for col in range(10):

                if not blocks[row][col]:
                    continue

                x = start_x + col * (block_width + block_gap[0])
                y = start_y + row * (block_height + 5)

                screen.blit(block, (x, y))

        screen.blit(bat, (px - bat_size[0], py - bat_size[1]))

        screen.blit(ball, (bx - ball_size, by - ball_size))

        if game_over:
            font = pygame.font.SysFont("malgungothic", 100)

            text = font.render(
                "GAME OVER",
                True,
                (255, 50, 50)
            )

            text_rect = text.get_rect(
                center=(WIDTH / 2, HEIGHT / 2)
            )

            screen.blit(text, text_rect)

            small_font = pygame.font.SysFont("malgungothic", 40)
            restart = small_font.render(
                "Press R to restart",
                True,
                (255, 255, 255)
            )

            screen.blit(
                restart,
                restart.get_rect(
                    center=(WIDTH / 2, HEIGHT / 2 + 70)
                )
            )

        if clear:
            font = pygame.font.SysFont("malgungothic", 100)

            text = font.render(
                "CLEAR!",
                True,
                (255, 255, 0)
            )

            text_rect = text.get_rect(
                center=(WIDTH / 2, HEIGHT / 2)
            )

            screen.blit(text, text_rect)

            small_font = pygame.font.SysFont("malgungothic", 40)
            restart = small_font.render(
                "Press R to restart",
                True,
                (255, 255, 255)
            )

            screen.blit(
                restart,
                restart.get_rect(
                    center=(WIDTH / 2, HEIGHT / 2 + 70)
                )
            )

        pygame.display.flip()

if __name__ == "__main__":
    main()
