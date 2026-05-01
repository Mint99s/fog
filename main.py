import pygame
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

from game.game import Game


def main():
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"游戏出错: {e}")
        import traceback
        traceback.print_exc()
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
