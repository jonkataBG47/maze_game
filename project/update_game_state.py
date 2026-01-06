import pygame
from project.empty_fields import fin_empty_fields
def update_game_state(new_pos, player_pos, maze, bomb, goal,row,col):
    pygame.mixer.pre_init(44100, -16, 2, 256)
    pygame.init()
    collect_item_sound = pygame.mixer.Sound('../sound/Arcade Game Collect Item Sound Effect.wav')
    teleport_sound = pygame.mixer.Sound('../sound/Dragonball Teleport Sound Effect  shorts.wav')
    if not (0 <= new_pos[0] < len(maze) and 0 <= new_pos[1] < len(maze[0])):
        return player_pos, bomb, False
    if maze[new_pos[0]][new_pos[1]] == 'B':
        bomb += 1
        collect_item_sound.play()
        maze[new_pos[0]][new_pos[1]] = ' '
    if maze[new_pos[0]][new_pos[1]] == 'T':
        maze[new_pos[0]][new_pos[1]] = ' '
        teleport_sound.play()
        new_pos = fin_empty_fields(row,col,maze)
    if maze[new_pos[0]][new_pos[1]] != '#':
        player_pos = new_pos
    win = (tuple(player_pos) == goal)
    return player_pos, bomb, win