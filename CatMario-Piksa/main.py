import pygame
from config import * # Alternativa: import config (config.proměna)
from game.game import Game

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Kočičárna")

    running_app = True
    while running_app:
        game = Game(screen)

        start = game.show_start_menu()
        if not start:
            break

        game.run()

        restart = game.show_end_menu()
        if not restart:
            break
        # pokud restart=True, smyčka vytvoří novou instanci Game a začne znovu

    pygame.quit()

if __name__ == "__main__":
    main()