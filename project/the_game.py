import pygame
import random
import time
from project.movement import handle_input
from project.update_game_state import update_game_state
from project.shortest_path import shortest_path
from project.draw import draw_maze
from project.the_maze import maze
from project.empty_fields import fin_empty_fields
def start_game():
    pygame.init()
    pygame.mixer.pre_init(44100, -16, 2, 256)
    game_over_sound = pygame.mixer.Sound('../sound/Game Over sound effect.wav')
    game_win_sound = pygame.mixer.Sound('../sound/WIN sound effect no copyright.wav')
    time_stop = time.time()
    start_time = time.time()
    maze_data = maze()
    cell_size = 30
    rows, cols = len(maze_data), len(maze_data[0])
    screen = pygame.display.set_mode((cols * cell_size, rows * cell_size))
    pygame.display.set_caption("Maze Game")
    bomb_directions = {
        pygame.K_w: (-1, 0),
        pygame.K_s: (1, 0),
        pygame.K_a: (0, -1),
        pygame.K_d: (0, 1),
    }
    positions = [(r, c) for r in range(rows) for c in range(cols) if maze_data[r][c] == '0']
    random.shuffle(positions)
    start, goal = positions[0], positions[1]
    maze_data[start[0]][start[1]] = '*'
    player_pos = list(start)
    enemy_pos = list(positions[1])
    bomb = 0
    running = True
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 100)
    while running:
        draw_maze(screen, rows, cols, cell_size, maze_data, player_pos,enemy_pos, start_time, bomb)
        clock.tick(15)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        new_pos, bomb = handle_input(player_pos, maze_data, bomb, bomb_directions)
        player_pos, bomb, win = update_game_state(new_pos, player_pos, maze_data, bomb, goal,rows,cols)
        if time.time() - time_stop >= 0.15:
            time_stop = time.time()
            path = shortest_path(maze_data, tuple(enemy_pos), tuple(player_pos))
            if len(path) > 1:
                enemy_pos = list(path[1])
        if enemy_pos == player_pos and win == False:
            if bomb >= 1:
                enemy_pos = fin_empty_fields(rows,cols,maze_data)
                bomb -= 1
                continue
            pygame.mixer.music.stop()
            game_over_sound.play()
            lose_text = font.render("GAME OVER", True, (255, 0, 0))
            screen.blit(lose_text, (cols * cell_size // 2 - 200, rows * cell_size // 2-20))
            pygame.display.flip()
            pygame.time.wait(3500)
            running = False
        if win:
            pygame.mixer.music.stop()
            game_win_sound.play()
            win_text = font.render("YOU WIN!", True, (255, 215, 0))
            screen.blit(win_text, (cols * cell_size // 2 - 120, rows * cell_size // 2 - 20))
            pygame.display.flip()
            pygame.time.wait(3000)
            running = False