import numpy as np

# Board symbols
EMPTY = "-"
BOT = 1
HUMAN = 0

# Initial board
cur_state = EMPTY * 9


def moves(s):
    return [i for i in range(9) if s[i] == EMPTY]


def next_state(player, move, s):
    move = int(move)
    return s[:move] + str(player) + s[move + 1:]


def cal_reward(s):
    # Columns
    for i in range(3):
        if s[i] == s[i + 3] == s[i + 6] != EMPTY:
            return int(s[i])

    # Rows
    for i in range(0, 9, 3):
        if s[i] == s[i + 1] == s[i + 2] != EMPTY:
            return int(s[i])

    # Diagonals
    if s[0] == s[4] == s[8] != EMPTY:
        return int(s[0])

    if s[2] == s[4] == s[6] != EMPTY:
        return int(s[2])

    return None  # game not finished


# Minimax algorithm
def min_max(board, player):
    winner = cal_reward(board)
    if winner is not None:
        if winner == BOT:
            return 1, -1
        else:
            return -1, -1

    legal_moves = moves(board)
    if not legal_moves:
        return 0, -1  # draw

    if player == BOT:  # maximize
        best = [-float("inf"), None]
        for m in legal_moves:
            score, _ = min_max(next_state(BOT, m, board), HUMAN)
            if score > best[0]:
                best = [score, m]
        return best

    else:  # minimize
        best = [float("inf"), None]
        for m in legal_moves:
            score, _ = min_max(next_state(HUMAN, m, board), BOT)
            if score < best[0]:
                best = [score, m]
        return best


def show(board):
    for i in range(3):
        j = 3 * i
        print(board[j], "|", board[j + 1], "|", board[j + 2])
        if i != 2:
            print("---------")
    print()


def convert(i, j):
    return 3 * i + j


# ---------------- GAME LOOP ---------------- #

board = cur_state
player = HUMAN
turn = 0

while turn < 9:
    show(board)

    if player == BOT:
        print("🤖 Bot playing...")
        move = min_max(board, BOT)[1]
        board = next_state(BOT, move, board)

        if cal_reward(board) == BOT:
            show(board)
            print("🤖 Bot wins!")
            break

    else:
        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter col (0-2): "))
            move = convert(row, col)

            if move not in moves(board):
                print("❌ Invalid move, try again")
                continue

            board = next_state(HUMAN, move, board)

            if cal_reward(board) == HUMAN:
                show(board)
                print("🎉 Player wins!")
                break

        except:
            print("❌ Invalid input")
            continue

    player = (player + 1) % 2
    turn += 1

if turn >= 9 and cal_reward(board) is None:
    show(board)
    print("🤝 Draw")

    