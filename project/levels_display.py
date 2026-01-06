import pygame


def game_levels():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Levels")
    screen.fill((0, 0, 0))
    levels = [
        pygame.Rect(50 + (i % 5) * 150, 20 + (i // 5) * 150, 100, 100)
        for i in range(20)
    ]
    running = True
    while running:
        font = pygame.font.Font(None, 54)

        for i, rect in enumerate(levels):
            pygame.draw.rect(screen, (255, 0, 255), rect)
            text = font.render(str(i + 1), True, (0, 0, 0))
            screen.blit(text, text.get_rect(center=rect.center))

        pygame.display.flip()
game_levels()