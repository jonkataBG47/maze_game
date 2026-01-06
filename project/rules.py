import pygame
from project.start_menu import draw_start_menu
pygame.init()

def draw(screen, back_button_rect):
    screen.fill((0, 0, 0))
    font = pygame.font.Font(None, 26)

    rules_text = [
        "RULES",
        "",
        "• Reach the exit (*).",
        "• Move: Arrow Keys.",
        "• Pick up bombs (B).",
        "• Use bombs to destroy walls:",
        "  Hold Shift + WASD.",
        "• Teleporters (T) teleport once.",
        "• Walls block you unless destroyed.",
        "• Enemy follows you. If it catches you:",
        "  Game Over, unless you have a bomb.",
        "• With a bomb, you survive and lose 1 bomb.",
        "• Timer shows time spent.",
        "",
        "Press BACK to return."
    ]

    y_offset = 20
    for line in rules_text:
        rendered = font.render(line, True, (200, 200, 200))
        screen.blit(rendered, (50, y_offset))
        y_offset += 35

    pygame.draw.rect(screen, (255, 0, 0), back_button_rect)
    back_text = font.render("BACK", True, (255, 255, 255))
    text_rect = back_text.get_rect(center=back_button_rect.center)
    screen.blit(back_text, text_rect)

def rules_display():
    screen = pygame.display.set_mode((800, 600))
    back_button_rect = pygame.Rect(600, 500, 150, 50)
    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if back_button_rect.collidepoint(event.pos):
                    draw_start_menu()
                    run = False
        draw(screen, back_button_rect)
        pygame.display.flip()

