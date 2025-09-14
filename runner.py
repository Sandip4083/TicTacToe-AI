import pygame
import sys
import time
import tictactoe as ttt

pygame.init()
size = width, height = 600, 400

# Colors
black = (0, 0, 0)
white = (255, 255, 255)

screen = pygame.display.set_mode(size)
pygame.display.set_caption("Tic Tac Toe with AI")

# Use system fonts (no external file required)
mediumFont = pygame.font.SysFont("arial", 28)
largeFont = pygame.font.SysFont("arial", 40)
moveFont = pygame.font.SysFont("arial", 60)

user = None
board = ttt.initial_state()
ai_turn = False

while True:

    click_pos = None  # store mouse click once per frame

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            click_pos = pygame.mouse.get_pos()

    screen.fill(black)

    # Let user choose a player.
    if user is None:

        # Draw title
        title = largeFont.render("Play Tic-Tac-Toe", True, white)
        titleRect = title.get_rect(center=(width / 2, 50))
        screen.blit(title, titleRect)

        # Draw buttons
        playXButton = pygame.Rect((width / 8), (height / 2), width / 4, 50)
        playX = mediumFont.render("Play as X", True, black)
        pygame.draw.rect(screen, white, playXButton)
        screen.blit(playX, playX.get_rect(center=playXButton.center))

        playOButton = pygame.Rect(5 * (width / 8), (height / 2), width / 4, 50)
        playO = mediumFont.render("Play as O", True, black)
        pygame.draw.rect(screen, white, playOButton)
        screen.blit(playO, playO.get_rect(center=playOButton.center))

        # Check if button is clicked
        if click_pos:
            if playXButton.collidepoint(click_pos):
                pygame.time.delay(200)
                user = ttt.X
            elif playOButton.collidepoint(click_pos):
                pygame.time.delay(200)
                user = ttt.O

    else:
        # Draw game board
        tile_size = 80
        tile_origin = (width / 2 - (1.5 * tile_size), height / 2 - (1.5 * tile_size))
        tiles = []
        for i in range(3):
            row = []
            for j in range(3):
                rect = pygame.Rect(
                    tile_origin[0] + j * tile_size,
                    tile_origin[1] + i * tile_size,
                    tile_size,
                    tile_size,
                )
                pygame.draw.rect(screen, white, rect, 3)

                if board[i][j] != ttt.EMPTY:
                    move = moveFont.render(board[i][j], True, white)
                    screen.blit(move, move.get_rect(center=rect.center))
                row.append(rect)
            tiles.append(row)

        game_over = ttt.terminal(board)
        player = ttt.player(board)

        # Show title
        if game_over:
            winner = ttt.winner(board)
            if winner is None:
                title = "Game Over: Tie."
            else:
                title = f"Game Over: {winner} wins."
        elif user == player:
            title = f"Play as {user}"
        else:
            title = "Computer thinking..."
        screen.blit(
            largeFont.render(title, True, white),
            largeFont.render(title, True, white).get_rect(center=(width / 2, 30)),
        )

        # AI move
        if user != player and not game_over:
            if ai_turn:
                pygame.time.delay(500)  # smoother than time.sleep
                move = ttt.minimax(board)
                board = ttt.result(board, move)
                ai_turn = False
            else:
                ai_turn = True

        # User move
        if click_pos and user == player and not game_over:
            for i in range(3):
                for j in range(3):
                    if board[i][j] == ttt.EMPTY and tiles[i][j].collidepoint(click_pos):
                        board = ttt.result(board, (i, j))

        # Play again button
        if game_over:
            againButton = pygame.Rect(width / 3, height - 65, width / 3, 50)
            again = mediumFont.render("Play Again", True, black)
            pygame.draw.rect(screen, white, againButton)
            screen.blit(again, again.get_rect(center=againButton.center))

            if click_pos and againButton.collidepoint(click_pos):
                pygame.time.delay(200)
                user = None
                board = ttt.initial_state()
                ai_turn = False

    pygame.display.flip()
