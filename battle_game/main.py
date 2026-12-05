import pygame, sys, random

pygame.init()
screen = pygame.display.set_mode((0, 0))
rx = screen.width/612
ry = screen.height/367
clock = pygame.time.Clock()
score = 0
fnt = pygame.font.SysFont(None, 50)
player_img = {
    "right":{
        "idle":pygame.transform.scale_by(pygame.image.load("image/player.png"), (rx+ry)),
        "shoot":pygame.transform.scale_by(pygame.image.load("image/shoot.png"), (rx+ry)),
        "attack":pygame.transform.scale_by(pygame.image.load("image/attack.png"), (rx+ry))
    }, "left":{
        "idle":pygame.transform.scale_by(pygame.transform.flip(pygame.image.load("image/player.png"), True, False), (rx+ry)),
        "shoot":pygame.transform.scale_by(pygame.transform.flip(pygame.image.load("image/shoot.png"), True, False), (rx+ry)),
        "attack":pygame.transform.scale_by(pygame.transform.flip(pygame.image.load("image/attack.png"), True, False), (rx+ry))
    }
}
player_dir = "right"
player_idx = "idle"
player_time = 0

enemy = [[False, 0, 0, 0] for _ in range(50)] #(f:bool, x:float? int?, y:float? int?, dir:1 or -1)
enemy_img = {
    -1:[
        pygame.transform.scale_by(pygame.image.load("image/enemy1.png"), (rx+ry)),
        pygame.transform.scale_by(pygame.image.load("image/enemy2.png"), (rx+ry))
    ], 1:[
        pygame.transform.scale_by(pygame.transform.flip(pygame.image.load("image/enemy1.png"), True, False), (rx+ry)),
        pygame.transform.scale_by(pygame.transform.flip(pygame.image.load("image/enemy2.png"), True, False), (rx+ry))
    ]
}
enemy_spawn_time = 0

px, py = (screen.width//2, screen.height//2+100)

bg_img=pygame.transform.scale_by(pygame.image.load("image/bg.jpg"), (rx+ry)/2)

while 1:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_RIGHT:
                player_time = 0.1
                player_dir = "right"
                player_idx = random.choice(["shoot", "attack"])
            if event.key == pygame.K_LEFT:
                player_time = 0.1
                player_dir = "left"
                player_idx = random.choice(["shoot", "attack"])
    player_time = max(player_time-dt, 0)
    if player_time <= 0:
        player_idx = "idle"

    enemy_spawn_time = max(enemy_spawn_time-dt, 0)


    screen.blit(bg_img, (0, 0))
    for i in range(50):
        if not enemy[i][0]:
            if not enemy_spawn_time:
                enemy[i][0] = True
                enemy[i][3] = random.choice([1, -1])
                enemy[i][2] = 700
                enemy[i][1] = (-(enemy[i][3]-1)//2)*screen.width
            continue
        else:
            enemy[i][1] += enemy[i][3]*dt*100
            screen.blit(enemy_img[enemy[i][3]][0], (enemy[i][1], enemy[i][2]))
            if 0 < px - enemy[i][1] - enemy_img[enemy[i][3]][0].width//2 < 100 and player_dir == "left":
                if player_time:
                    enemy[i][0] = False
                    score += 1
                    print(f'score = {score}')
                    continue

            if -100 < px - enemy[i][1] - enemy_img[enemy[i][3]][0].width//2 < 0 and player_dir == "right":
                if player_time:
                    enemy[i][0] = False
                    score += 1
                    print(f'score = {score}')
                    continue



    screen.blit(player_img[player_dir][player_idx], (px-player_img[player_dir][player_idx].width//2, py))

    text = fnt.render(f'score = {score}', True, (0, 0, 0))
    screen.blit(text, (0, 0))

    pygame.display.update()





































































