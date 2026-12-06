"""GUI launcher for all games in the School Game Development Club."""
#https://drive.google.com/file/d/1_d3VWfymCW4E45nIXEPEa01h8sqmORsE/view?usp=sharing

import importlib.util
from pathlib import Path

import pygame

ROOT = Path(__file__).resolve().parent
GAMES = [
    ("바운스 볼", "Bounce Ball", "bounce_ball/main.py"),
    ("피하기", "Avoid", "avoid/main.py"),
    ("배틀 게임", "Battle Game", "battle_game/main.py"),
    ("벽돌 깨기", "Break Brick", "break_brick/break block.py"),
]
CREATORS = "한준수, 선도현, 김시우, 이우빈, 김무영, 이서준"

TEXT = {
    "ko": {
        "title": "게임 개발 동아리 발표",
        "play": "플레이",
        "settings": "설정",
        "creator": "제작자",
        "choose": "게임을 선택하세요.",
        "language": "언어",
        "theme": "테마",
        "back": "← 뒤로",
        "esc": "ESC: 종료",
        "creators": "제작자",
        "members": CREATORS,
    },
    "en": {
        "title": "Game Development Club",
        "play": "Play",
        "settings": "Settings",
        "creator": "Creators",
        "choose": "Choose a game.",
        "language": "Language",
        "theme": "Theme",
        "back": "← Back",
        "esc": "ESC: Quit",
        "creators": "Creators",
        "members": "Han Jun-su, Sun Do-hyeon, Kim Si-u, Lee U-bin, Kim Mu-yeong, Lee Seo-jun",
    },
}

THEMES = {
    "Blue": {
        "background": (24, 30, 46),
        "button": (54, 76, 112),
        "hover": (85, 145, 235),
        "text": (245, 247, 255),
        "muted": (170, 180, 200),
    },
    "Dark": {
        "background": (18, 18, 22),
        "button": (55, 57, 65),
        "hover": (105, 108, 120),
        "text": (245, 245, 248),
        "muted": (165, 165, 175),
    },
    "Light": {
        "background": (236, 240, 246),
        "button": (202, 214, 230),
        "hover": (125, 165, 215),
        "text": (30, 38, 52),
        "muted": (85, 95, 110),
    },
}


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
    small_font = pygame.font.SysFont("malgungothic", max(18, height // 55))
    title_font = pygame.font.SysFont("malgungothic", max(36, height // 18))

    button_width = min(520, width * 2 // 3)
    button_height = 58
    center_x = width // 2

    def centered_button(cx, cy, w, h=button_height):
        return pygame.Rect(cx - w // 2, cy - h // 2, w, h)

    title_menu = [
        (centered_button(center_x, height // 2 - 70 + i * 78, button_width), label, status)
        for i, (label, status) in enumerate(
            [("play", "choose"), ("settings", "setting"), ("creator", "creator")]
        )
    ]
    game_menu = [
        (centered_button(center_x, height // 2 - 150 + i * 78, button_width), i)
        for i in range(len(GAMES))
    ]
    back_manu = pygame.Rect(20, 20, 150, 56)

    control_width = min(160, max(110, width // 10))
    language_buttons = {
        "ko": centered_button(center_x - control_width // 2 - 8, height // 2 - 70, control_width),
        "en": centered_button(center_x + control_width // 2 + 8, height // 2 - 70, control_width),
    }
    theme_gap = min(18, width // 100)
    theme_width = min(150, max(100, (width - 2 * (center_x - 300) - 2 * theme_gap) // 3))
    theme_buttons = {
        theme: centered_button(
            center_x + (i - 1) * (theme_width + theme_gap), height // 2 + 80, theme_width
        )
        for i, theme in enumerate(THEMES)
    }

    language = "ko"
    theme = "Blue"
    status = "title"
    running = True

    while running:
        mouse_pos = pygame.mouse.get_pos()
        strings = TEXT[language]
        colors = THEMES[theme]

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if status == "title":
                    for rect, key, next_status in title_menu:
                        if rect.collidepoint(event.pos):
                            status = next_status
                            break
                elif back_manu.collidepoint(event.pos):
                    status = "title"
                elif status == "choose":
                    for rect, game_index in game_menu:
                        if rect.collidepoint(event.pos):
                            run_game(GAMES[game_index][2], screen)
                            break
                elif status == "setting":
                    for key, rect in language_buttons.items():
                        if rect.collidepoint(event.pos):
                            language = key
                            break
                    for name, rect in theme_buttons.items():
                        if rect.collidepoint(event.pos):
                            theme = name
                            break

        screen.fill(colors["background"])
        if status == "title":
            title = title_font.render(strings["title"], True, colors["text"])
            screen.blit(title, title.get_rect(center=(center_x, height // 5)))

            for rect, key, _ in title_menu:
                pygame.draw.rect(
                    screen,
                    colors["hover"] if rect.collidepoint(mouse_pos) else colors["button"],
                    rect,
                    border_radius=12,
                )
                label = font.render(strings[key], True, colors["text"])
                screen.blit(label, label.get_rect(center=rect.center))

        elif status == "choose":
            title = title_font.render(strings["choose"], True, colors["text"])
            screen.blit(title, title.get_rect(center=(center_x, height // 5)))
            for rect, game_index in game_menu:
                pygame.draw.rect(
                    screen,
                    colors["hover"] if rect.collidepoint(mouse_pos) else colors["button"],
                    rect,
                    border_radius=12,
                )
                label = font.render(GAMES[game_index][0 if language == "ko" else 1], True, colors["text"])
                screen.blit(label, label.get_rect(center=rect.center))

        elif status == "setting":
            title = title_font.render(strings["settings"], True, colors["text"])
            screen.blit(title, title.get_rect(center=(center_x, height // 5)))
            language_label = font.render(strings["language"], True, colors["text"])
            theme_label = font.render(strings["theme"], True, colors["text"])
            screen.blit(language_label, language_label.get_rect(center=(center_x, height // 2 - 145)))
            screen.blit(theme_label, theme_label.get_rect(center=(center_x, height // 2 + 5)))

            for key, rect in language_buttons.items():
                selected = language == key
                pygame.draw.rect(
                    screen,
                    colors["hover"] if selected or rect.collidepoint(mouse_pos) else colors["button"],
                    rect,
                    border_radius=10,
                )
                label = font.render("한국어" if key == "ko" else "English", True, colors["text"])
                screen.blit(label, label.get_rect(center=rect.center))

            for name, rect in theme_buttons.items():
                selected = theme == name
                pygame.draw.rect(
                    screen,
                    colors["hover"] if selected or rect.collidepoint(mouse_pos) else colors["button"],
                    rect,
                    border_radius=10,
                )
                label = small_font.render(name, True, colors["text"])
                screen.blit(label, label.get_rect(center=rect.center))

        elif status == "creator":
            title = title_font.render(strings["creators"], True, colors["text"])
            names = font.render(CREATORS, True, colors["text"])
            screen.blit(title, title.get_rect(center=(center_x, height // 3)))
            screen.blit(names, names.get_rect(center=(center_x, height // 2)))

        if status != "title":
            pygame.draw.rect(
                screen,
                colors["hover"] if back_manu.collidepoint(mouse_pos) else colors["button"],
                back_manu,
                border_radius=10,
            )
            back_label = small_font.render(strings["back"], True, colors["text"])
            screen.blit(back_label, back_label.get_rect(center=back_manu.center))

        hint = small_font.render(strings["esc"], True, colors["muted"])
        screen.blit(hint, hint.get_rect(center=(center_x, height - 35)))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
