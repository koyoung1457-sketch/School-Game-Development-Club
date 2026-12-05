import pygame
import sys, time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
def main(screen=None):
    pygame.init()

    # 화면 크기
    if screen is None:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    WIDTH, HEIGHT = screen.get_size()
    pygame.display.set_caption("Bounce Ball")

    clock = pygame.time.Clock()

    # 색상
    WHITE = (255, 255, 255)
    BLUE = (89, 182, 222)
    GREEN = (255, 255, 0)
    BLACK = (0, 0, 0)

    vx = 0
    vy = 0

    gravity = 0.6
    jump_power = -14
    # 공 설정
    # 공 설정
    ball_x = 240
    ball_y = 680
    ball_radius = 20
    ball_image = pygame.transform.scale(pygame.image.load(BASE_DIR / "image" / "ball.png"), (40, 40))
    star_image = pygame.image.load(BASE_DIR / "image" / "star.png")

    clear_sound = pygame.mixer.Sound(BASE_DIR / "sound" / "클리어.mp3")
    die_sound = pygame.mixer.Sound(BASE_DIR / "sound" / "사망.mp3")
    jump_sound = pygame.mixer.Sound(BASE_DIR / "sound" / "점프.mp3")

    # 발판
    platforms = []

    # 가시
    thorns = []

    clear = pygame.Rect(540, 9, 8, 8)

    def set_stage(stage):
        nonlocal ball_x, ball_y, platforms, thorns, clear
        if stage == 1:
            ball_x, ball_y, platforms, thorns, clear = (200, 800,
                    [
                     pygame.Rect(100, 880, 250, 50),
                     pygame.Rect(500, 880, 250, 50),
                     pygame.Rect(900, 880, 250, 50),
                     pygame.Rect(1300, 880, 250, 50),
                     pygame.Rect(1700, 880, 250, 50)
                     ],
                    [

                    ],
                    pygame.Rect(1850, 800, 50, 50))
        elif stage == 2:
            ball_x, ball_y, platforms, thorns, clear = (
                200, 800,
                    [
                     pygame.Rect(100, 900, 250, 50),
                     pygame.Rect(500, 800, 250, 50),
                     pygame.Rect(900, 700, 250, 50),
                     pygame.Rect(1300, 800, 250, 50),
                     pygame.Rect(1700, 900, 250, 50)
                     ],
                    [

                    ],
                    pygame.Rect(1850, 800, 50, 50))
    stage = 1
    set_stage(stage)
    running = True

    while running:

        clock.tick(60)

        # -----------------
        # 이벤트
        # -----------------
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # -----------------
        # 입력
        # -----------------
        vx = 0
        press = pygame.key.get_pressed()
        if press[pygame.K_LEFT]:
                vx = -5
        if press[pygame.K_RIGHT]:
                vx = 5

        # -----------------
        # X축 이동
        # -----------------
        ball_x += vx

        ball_rect = pygame.Rect(
            int(ball_x - ball_radius),
            int(ball_y - ball_radius),
            ball_radius * 2,
            ball_radius * 2
        )

        # 발판과 가로 충돌
        for p in platforms:

            if p.colliderect(ball_rect):

                if vx > 0:
                    # 오른쪽으로 이동하다 충돌
                    ball_x = p.left - ball_radius

                elif vx < 0:
                    # 왼쪽으로 이동하다 충돌
                    ball_x = p.right + ball_radius

        # -----------------
        # 벽 충돌
        # -----------------
        if ball_x < ball_radius:
            ball_x = ball_radius

        if ball_x > WIDTH - ball_radius:
            ball_x = WIDTH - ball_radius

        # -----------------
        # Y축 이동
        # -----------------
        vy += gravity
        ball_y += vy

        ball_rect = pygame.Rect(
            int(ball_x - ball_radius),
            int(ball_y - ball_radius),
            ball_radius * 2,
            ball_radius * 2
        )

        # -----------------
        # 발판 충돌
        # -----------------
        for p in platforms:

            if ball_rect.colliderect(p):

                # 아래로 떨어지는 중
                if vy > 0:

                    ball_y = p.top - ball_radius
                    vy = jump_power
                    jump_sound.play()

                # 위로 올라가는 중
                elif vy < 0:

                    ball_y = p.bottom + ball_radius
                    vy *= -0.5
        ball_rect = pygame.Rect(
            int(ball_x - ball_radius),
            int(ball_y - ball_radius),
            ball_radius * 2,
            ball_radius * 2
        )
        for t in thorns:
            if t.colliderect(ball_rect):
                set_stage(stage)


        # -----------------
        # 클리어
        # -----------------
        if clear.colliderect(pygame.Rect(ball_x - ball_radius, ball_y - ball_radius, ball_radius*2, ball_radius*2)):
            stage += 1
            clear_sound.play()
            time.sleep(1)
            set_stage(stage)
        # -----------------
        # 게임오버
        # -----------------
        if ball_y - ball_radius > HEIGHT:
            die_sound.play()
            time.sleep(2)
            set_stage(stage)

        # -----------------
        # 그리기
        # -----------------
        screen.fill(BLUE)

        for p in platforms:

            pygame.draw.rect(
                screen,
                BLACK,
                (p.x - 3, p.y - 3, p.width + 6, p.height + 6)
            )

            pygame.draw.rect(
                screen,
                WHITE,
                p
            )
        for t in thorns:
            pygame.draw.polygon(screen, (255, 0, 0), (t.bottomleft, t.bottomright, t.midtop))
            pygame.draw.polygon(screen, (0, 0, 0), (t.bottomleft, t.bottomright, t.midtop), 3)
        screen.blit(star_image, clear.topleft)
        screen.blit(ball_image, (int(ball_x)-ball_radius, int(ball_y)-ball_radius))

        pygame.display.flip()

if __name__ == "__main__":
    main()