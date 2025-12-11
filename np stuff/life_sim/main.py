import numpy as np
import pygame
import random
from numba import njit

w, h = 700, 700
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption('Life sim - TREAT WITH CARE')

grid_size = (125, 125)
grid = np.zeros(grid_size, dtype=int)
cell_size = w // grid_size[0] 

def restart():
    global grid
    grid = np.zeros(grid_size, dtype=int)
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if random.choice([0]*1 + [1]) == 1:
                grid[y][x] = 1

neighbors_offsets = (
    (-1, 1),
    (0, 1),
    (1, 1),
    (1, 0),
    (0, -1),
    (-1, -1),
    (-1, 0),
    (1, -1),
)

run = True

@njit
def count_neighbors(grid, cell_x, cell_y):
    """
    Counts how many live neighbors (value 1) exist around the cell (cell_x, cell_y)
    in the grid matrix.
    """
    total_live_neighbors = 0

    neighbor_offsets = (
        (-1, 1),   # top-left
        (0, 1),    # top
        (1, 1),    # top-right
        (1, 0),    # right
        (0, -1),   # bottom
        (-1, -1),  # bottom-left
        (-1, 0),   # left
        (1, -1),   # bottom-right
    )

    for offset_x, offset_y in neighbor_offsets:
        neighbor_x = cell_x + offset_x
        neighbor_y = cell_y + offset_y

        if 0 <= neighbor_x < grid.shape[1] and 0 <= neighbor_y < grid.shape[0]:
            total_live_neighbors += grid[neighbor_y][neighbor_x]

    return total_live_neighbors

clock = pygame.time.Clock()

while run:
    clock.tick(25)
    screen.fill((0, 0, 0))
    new_grid = np.zeros_like(grid)
    
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            n_neighbors = count_neighbors(grid, x, y)
            color = (255, 255, 255)
            
            if grid[y][x] != 0:
                if n_neighbors in [2, 3]:
                    new_grid[y][x] = 1
            else:
                if n_neighbors == 3:
                    new_grid[y][x] = 1
    
    grid = new_grid
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart()
    
    surface = pygame.surfarray.make_surface(grid*255)  # grid with 0 and 1
    surface = pygame.transform.scale(surface, (w, h))
    screen.blit(surface, (0, 0))

    
    pygame.display.flip()
