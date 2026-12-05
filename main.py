import bounce_ball.main
running = True
while 1:
    while 1:
        try:
            game = input("게임을 선택해 주세요.\n   1: 바운스 볼\n   quit: 종료\n>>>")
            if game == "quit":
                running = False
                break
            game = int(game)
            break
        except ValueError:
            print("숫자 또는 quit만 입력해 주세요.")
        except EOFError:
            print("다시 입력해 주세요.")
    if not running:
        break
    if game == 1:
        bounce_ball.main.main()
    else:
        print("없는 게임입니다. 다시 시도해 주세요.")