import pygame
def handle_input(player_pos, maze, bomb, bomb_directions):
    keys = pygame.key.get_pressed()
    new_pos = player_pos.copy()
    if keys[pygame.K_UP]:
        new_pos[0] -= 1
    elif keys[pygame.K_DOWN]:
        new_pos[0] += 1
    elif keys[pygame.K_LEFT]:
        new_pos[1] -= 1
    elif keys[pygame.K_RIGHT]:
        new_pos[1] += 1
    elif keys[pygame.K_LSHIFT] and bomb > 0:
        for key, (dr, dc) in bomb_directions.items():
            if keys[key]:
                br = player_pos[0] + dr
                bc = player_pos[1] + dc
                if 0 <= br < len(maze) and 0 <= bc < len(maze[0]):
                    if maze[br][bc] == '#':
                        maze[br][bc] = ' '
                        bomb -= 1
                break
    return new_pos, bomb