"""GUI launcher for all games in the School Game Development Club."""
#https://drive.google.com/file/d/1ekv5rxAegPa4DiN7o3OVS8OugigNKJSh/view?usp=drive_link
import importlib.util
from pathlib import Path

import pygame

ROOT = Path(__file__).resolve().parent
GAMES = [
    ("바운스 볼", "bounce_ball/main.py"),
    ("피하기", "avoid/main.py"),
    ("배틀 게임", "battle_game/main.py"),
    ("벽돌 깨기", "break_brick/break block.py"),
]


def run_game(relative_path, screen):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location("club_game", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"게임 파일을 불러올 수 없습니다: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main(screen)


def main():
    pygame.init()
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    width, height = screen.get_size()
    pygame.display.set_caption("게임 개발 동아리")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont("malgungothic", max(24, height // 28))
    title_font = pygame.font.SysFont("malgungothic", max(36, height // 18))
    buttons = [
        (pygame.Rect(width // 2 - min(260, width // 3), height // 2 - 150 + index * 78, min(520, width * 2 // 3), 58), name, path)
        for index, (name, path) in enumerate(GAMES)
    ]
    background = (24, 30, 46)
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                for rect, _, path in buttons:
                    if rect.collidepoint(event.pos):
                        run_game(path, screen)
                        break

        screen.fill(background)
        title = title_font.render("게임을 선택하세요", True, (245, 247, 255))
        screen.blit(title, title.get_rect(center=(width // 2, height // 5)))

        for rect, name, _ in buttons:
            hovered = rect.collidepoint(mouse_pos)
            color = (85, 145, 235) if hovered else (54, 76, 112)
            pygame.draw.rect(screen, color, rect, border_radius=12)
            label = font.render(name, True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=rect.center))

        hint = pygame.font.SysFont("malgungothic", max(18, height // 55)).render("ESC: 종료", True, (170, 180, 200))
        screen.blit(hint, hint.get_rect(center=(width // 2, height - 35)))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
