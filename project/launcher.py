import pygame
from project.rules import rules_display
from project.start_menu import draw_start_menu
from project.the_game import start_game
def main():
    while True:
        choice = draw_start_menu()
        if choice == "start":
            start_game()
            break
        elif choice == "rules":
             rules_display()
             continue
        elif choice == "quit":
            pygame.quit()
            break
if __name__ == "__main__":
    main()