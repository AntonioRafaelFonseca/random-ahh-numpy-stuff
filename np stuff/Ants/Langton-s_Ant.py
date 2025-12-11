import pygame, random
import numpy as np

pygame.init()
w, h = 640, 640
screen = pygame.display.set_mode((w, h))

grid_w, grid_h = 160, 160
cell_size = w // grid_w
grid = np.zeros((grid_h, grid_w), dtype=int)

# Posição inicial da formiga
ant_x, ant_y = grid_w // 2, grid_h // 2
ant_dir = random.choice([0, 90, 180, 270])  # 0=cima, 90=direita, 180=baixo, 270=esquerda

clock = pygame.time.Clock()
running = True

FPS = 700
iter = 0

fps = []

def mutate(percentage):
    global ant_dir
    if random.choice([0]*(percentage-1)+ [1]) == 1:
        ant_dir = ant_dir = random.choice([0, 90, 180, 270])

while running and iter < 110000:
    #mutate(random.randint(1, 1000))
    if not round(clock.get_fps()+1) in fps:
        fps.append(round(clock.get_fps()+1))
    pygame.display.set_caption(f'Ant, Iteration \# {iter}, fps: {round(clock.get_fps()+1)}')
    clock.tick(FPS)

    prev_x, prev_y = ant_x, ant_y  # posição anterior

    # Atualizar célula e direção
    if grid[ant_y, ant_x] == 0:
        grid[ant_y, ant_x] = 1
        ant_dir = (ant_dir + 90) % 360  # vira à direita
    else:
        grid[ant_y, ant_x] = 0
        ant_dir = (ant_dir - 90) % 360  # vira à esquerda

    # Mover formiga
    if ant_dir == 0:
        ant_y -= 1
    elif ant_dir == 90:
        ant_x += 1
    elif ant_dir == 180:
        ant_y += 1
    elif ant_dir == 270:
        ant_x -= 1

    # Mantém dentro da grid
    if ant_x < 0: ant_x = grid_w - 1
    elif ant_x >= grid_w: ant_x = 0
    if ant_y < 0: ant_y = grid_h - 1
    elif ant_y >= grid_h: ant_y = 0

    # --- Otimização: desenhar apenas células que mudaram ---
    # Célula anterior da formiga
    prev_color = (200, 200, 255) if grid[prev_y, prev_x] == 1 else (0, 0, 0)
    screen.fill(prev_color, (prev_x * cell_size, prev_y * cell_size, cell_size, cell_size))

    # Célula atual da formiga
    ant_color = (200, 200, 255) if grid[ant_y, ant_x] == 1 else (0, 0, 0)
    screen.fill(ant_color, (ant_x * cell_size, ant_y * cell_size, cell_size, cell_size))

    # Desenhar a formiga em vermelho
    pygame.draw.rect(screen, (255, 0, 0), (ant_x * cell_size, ant_y * cell_size, cell_size, cell_size))

    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    iter += 1
    pygame.display.flip()

avr_fps = 0

for i in fps:
    avr_fps += i
avr_fps //= len(fps)
print('max fps:', max(fps), '\n')

print('min fps:', min(fps), '\n')
print(f'average fps: {avr_fps}')
pygame.quit()
