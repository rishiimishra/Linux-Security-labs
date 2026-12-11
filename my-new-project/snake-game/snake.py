import random, os
W, H = 12, 12
snake = [(6, 6), (6, 5), (6, 4)]
d = "D"
food = (3, 8)
score = 0
score = 0
dirs = {"W": (-1, 0), "S": (1, 0), "A": (0, -1), "D": (0, 1)}
while True:
    os.system("clear")
    print(f"=== SNAKE CLI | Score: {score} ===")
    print("+" + "-" * W + "+")
    for r in range(H):
        row = "|"
        for c in range(W):
            if (r, c) == snake[0]: row += "@"
            elif (r, c) in snake: row += "o"
            elif (r, c) == food: row += "*"
            else: row += " "
        print(row + "|")
    print("+" + "-" * W + "+")
    cmd = input("Move [W/A/S/D, Enter=same, Q=quit]: ").strip().upper()
    if cmd == "Q": break
    if cmd in dirs: d = cmd
    nr, nc = snake[0][0] + dirs[d][0], snake[0][1] + dirs[d][1]
    if nr < 0 or nr >= H or nc < 0 or nc >= W or (nr, nc) in snake:
        print(f"GAME OVER! Final Score: {score}")
        break
    snake.insert(0, (nr, nc))
    if (nr, nc) == food:
        score += 10
        food = random.choice([(r, c) for r in range(H) for c in range(W) if (r, c) not in snake])
    else:
        snake.pop()
