import pygame

def draw_start_menu():
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Maze Game - Menu")
    pygame.mixer.pre_init(44100, -16, 2, 256)
    pygame.mixer.music.load('../sound/BackgroundSound.mp3')
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play(-1)
    font = pygame.font.Font(None, 50)
    screen.fill((0, 200, 255))
    button_start = pygame.Rect(300, 150, 200, 60)
    button_rules = pygame.Rect(300, 250, 200, 60)
    button_quit = pygame.Rect(300, 350, 200, 60)
    running = True
    while running:
        screen.fill((0, 200, 255))
        pygame.draw.rect(screen, (0, 255, 0), button_start)
        pygame.draw.rect(screen, (255, 0, 255), button_rules)
        pygame.draw.rect(screen, (255, 0, 0), button_quit)
        start_text = font.render("START", True, (0, 0, 0))
        rules_text = font.render("RULES", True, (0, 0, 0))
        quit_text = font.render("QUIT", True, (0, 0, 0))
        screen.blit(start_text, (button_start.x + 50, button_start.y + 10))
        screen.blit(rules_text, (button_rules.x + 55, button_rules.y + 10))
        screen.blit(quit_text, (button_quit.x + 65, button_quit.y + 10))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if button_start.collidepoint(mx, my):
                    pygame.mixer.music.stop()
                    return "start"
                if button_rules.collidepoint(mx, my):
                    return "rules"
                if button_quit.collidepoint(mx, my):
                    return "quit"
        pygame.display.flip()