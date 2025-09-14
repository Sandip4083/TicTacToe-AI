"""
Tic Tac Toe Player with Minimax AI + Difficulty Levels
"""

import math
import copy
import random

X = "X"
O = "O"
EMPTY = None


def initial_state():
    return [[EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY]]


def player(board):
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    return X if x_count == o_count else O


def actions(board):
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY}


def result(board, action):
    i, j = action
    if board[i][j] is not EMPTY:
        return copy.deepcopy(board)
    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    for p in [X, O]:
        for i in range(3):
            if all(board[i][j] == p for j in range(3)) or all(
                board[j][i] == p for j in range(3)
            ):
                return p
        if all(board[i][i] == p for i in range(3)) or all(
            board[i][2 - i] == p for i in range(3)
        ):
            return p
    return None


def terminal(board):
    return winner(board) is not None or all(
        cell is not EMPTY for row in board for cell in row
    )


def utility(board):
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    return 0


# -------------------------
# Minimax with alpha-beta
# -------------------------
def minimax(board):
    if terminal(board):
        return None

    current_player = player(board)

    def max_value(state, alpha, beta):
        if terminal(state):
            return utility(state), None
        v = -math.inf
        best_moves = []
        for action in actions(state):
            min_v, _ = min_value(result(state, action), alpha, beta)
            if min_v > v:
                v, best_moves = min_v, [action]
            elif min_v == v:
                best_moves.append(action)
            alpha = max(alpha, v)
            if beta <= alpha:
                break
        return v, random.choice(best_moves)

    def min_value(state, alpha, beta):
        if terminal(state):
            return utility(state), None
        v = math.inf
        best_moves = []
        for action in actions(state):
            max_v, _ = max_value(result(state, action), alpha, beta)
            if max_v < v:
                v, best_moves = max_v, [action]
            elif max_v == v:
                best_moves.append(action)
            beta = min(beta, v)
            if beta <= alpha:
                break
        return v, random.choice(best_moves)

    if current_player == X:
        return max_value(board, -math.inf, math.inf)[1]
    else:
        return min_value(board, -math.inf, math.inf)[1]


# -------------------------
# Difficulty Modes
# -------------------------
def ai_move(board, difficulty="hard"):
    """
    difficulty: "easy", "medium", "hard"
    """
    if terminal(board):
        return None

    # Easy → 70% random, 30% minimax
    if difficulty == "easy":
        if random.random() < 0.7:
            return random.choice(list(actions(board)))
        else:
            return minimax(board)

    # Medium → 40% random, 60% minimax
    if difficulty == "medium":
        if random.random() < 0.4:
            return random.choice(list(actions(board)))
        else:
            return minimax(board)

    # Hard → always minimax
    return minimax(board)
