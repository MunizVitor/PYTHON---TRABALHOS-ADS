import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame

from jogo_da_velha import branco, criar_board, faz_movimento, get_input_valido, \
    print_board, verifica_ganhador, verica_movimento

from minimax import movimento_ia, movimentoIA_facil, movimentoIA_medio

pygame.mixer.init()
pygame.mixer.music.load('musicavacuo.m4a')
pygame.mixer.music.play()

pygame.font.init()

def draw_board(win, board):
    height = 600
    width = 600
    tamanho = 600/3

    for i in range(1, 3):
        pygame.draw.line(win, (0, 0, 0), (0, i * tamanho),\
                              (width, i * tamanho), 3)
        
        pygame.draw.line(win, (0, 0, 0), (i * tamanho, 0), \
                         (i * tamanho, height), 3)
        
    font = pygame.font.SysFont('comicsans', 100)

    for i in range(3):
        for j in range(3):
            if board[i][j] != branco:
                x = j * tamanho
                y = i * tamanho
                text = font.render(board[i][j], True, (0, 0, 0))
                text_rect = text.get_rect(center=(x + tamanho/2, y + tamanho/2))
                win.blit(text, text_rect)


def draw_selection_screen(win):
    win.fill((70, 130, 180))
    font = pygame.font.SysFont('comicsans', 32)

    mensagens = [
        "Selecione a dificuldade:",
        "1 - Fácil",
        "2 - Médio",
        "3 - Difícil"
    ]

    for index, mensagem in enumerate(mensagens):
        text = font.render(mensagem, True, (255, 255, 255))
        win.blit(text, (40, 120 + index * 50))

    pygame.display.update()


def draw_status(win, dificuldade):
    if dificuldade is None:
        return

    font = pygame.font.SysFont('comicsans', 24)
    status = font.render(f"Dificuldade: {dificuldade}", True, (255, 255, 255))
    win.blit(status, (10, 10))


def redraw_window(win, board, dificuldade=None):
    win.fill((70, 130, 180))
    draw_board(win, board)
    draw_status(win, dificuldade)

def main():
    win = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Jogo da Velha")

    board = criar_board()
    dificuldade = None

    while dificuldade is None:
        draw_selection_screen(win)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    dificuldade = "Fácil"
                elif event.key == pygame.K_2:
                    dificuldade = "Médio"
                elif event.key == pygame.K_3:
                    dificuldade = "Difícil"

    redraw_window(win, board, dificuldade)
    pygame.display.update()

    jogador = 0
    ganhador = verifica_ganhador(board)

    while not ganhador:
        i = None
        j = None
        print_board(board)

        if jogador == 0:
            jogou = False

            while not jogou:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    elif event.type == pygame.MOUSEBUTTONUP:
                        pos = pygame.mouse.get_pos()
                        i = int(pos[1] / 200)
                        j = int(pos[0] / 200)
                        jogou = True
        else:
            if dificuldade == "Fácil":
                i, j = movimentoIA_facil(board, jogador)
            elif dificuldade == "Médio":
                i, j = movimentoIA_medio(board, jogador)
            else:
                i, j = movimento_ia(board, jogador)

        if verica_movimento(board, i, j):
            faz_movimento(board, i, j, jogador)
            jogador = (jogador + 1) % 2
        else:
            if jogador == 0:
                print("A posição informada já está ocupada")

        ganhador = verifica_ganhador(board)
        redraw_window(win, board, dificuldade)
        pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

main()