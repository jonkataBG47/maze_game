import pygame
pygame.init()
import time

def draw_maze(screen,rows,cols,cell_size,maze,player_pos,enemy_pos,start_time,bomb):
    screen.fill((0, 0, 0))
    font_for_bomb = pygame.font.Font(None, 50)
    font_for_timer = pygame.font.Font(None, 50)
    for r in range(rows):
        for c in range(cols):
            char = maze[r][c]
            x = c * cell_size
            y = r * cell_size
            if char == '#':
                color = (255, 0, 255)
            elif char == 'B':
                color = (0,0,0)
            elif char == 'T':
                color = (0,0,255)
            else:
                color = (255,255,255)

            pygame.draw.rect(screen, color, (x, y, cell_size, cell_size))
    ex, ey = enemy_pos[1] * cell_size, enemy_pos[0] * cell_size
    pygame.draw.rect(screen, (255, 50, 50), (ex, ey, cell_size, cell_size))
    bomb_des = font_for_bomb.render(f'B: {bomb}', True, (30, 30, 30))
    screen.blit(bomb_des, (50, 40))
    pygame.draw.rect(screen, (0, 255, 0), (player_pos[1] * cell_size, player_pos[0] * cell_size, cell_size, cell_size))
    timer = time.time() - start_time
    timer_des = font_for_timer.render(f'{round(timer, 2)}', True, (255, 255, 255))
    screen.blit(timer_des, (400, 40))
    pygame.display.flip()