import pygame
import numpy as np
import random

pygame.init()

w, h = 700, 700
screen = pygame.display.set_mode((w, h))

falling = False
grid_w = 100
grid = np.zeros((grid_w, grid_w), dtype=int)
cell_size = w//grid_w
current_cell = 0

run = True
clock = pygame.time.Clock()
def cycle_colors(t):
    t = t % 1536  # ciclo completo do arco-íris
    x = t % 256

    if t < 256:
        return (255, x, 0)         # vermelho → amarelo
    elif t < 512:
        return (255 - x, 255, 0)   # amarelo → verde
    elif t < 768:
        return (0, 255, x)         # verde → ciano
    elif t < 1024:
        return (0, 255 - x, 255)   # ciano → azul
    elif t < 1280:
        return (x, 0, 255)         # azul → magenta
    else:
        return (255, 0, 255 - x)   # magenta → vermelho

while run:
    clock.tick(45)
    mx, my = pygame.mouse.get_pos()
    screen.fill((0, 0, 0))

    previous_grid = np.copy(grid)

    for i in range(grid_w-1, -1, -1):
        for j in range(grid_w):
            if grid[i][j] != 0:
                current_cell += 1
                #color = (cycle_colors(current_cell))
                color = (197, 183, 142)
                if i < grid_w - 1:       #not on the bottom
                    if grid[i+1][j] == 0:                                # cair reto
                        grid[i][j], grid[i+1][j] = 0, 1

                    else:
                        moved = False

                        # tentar diagonal esquerda
                        if j > 0 and grid[i+1][j-1] == 0:
                            grid[i][j], grid[i+1][j-1] = 0, 1
                            moved = True

                        # tentar diagonal direita
                        elif j < grid_w-1 and grid[i+1][j+1] == 0:
                            grid[i][j], grid[i+1][j+1] = 0, 1
                            moved = True

                        #-------------------------------------------------------------------------------------------
                            
            if grid[i][j] != previous_grid[i][j] or previous_grid[i][j] == 1:
                rect = pygame.Rect(j*cell_size, i*cell_size, cell_size-1, cell_size-1)
                pygame.draw.rect(screen, color, rect)
    current_cell = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            falling = True
        elif event.type == pygame.MOUSEBUTTONUP:
            falling = False
    if falling and mx in range(1, w-1) and my in range(0, h-1):
        grid[my//cell_size][mx//cell_size] = 1
    
    pygame.display.flip()