import pygame
from game import Game

def main():
    pygame.init()
    width, height = 400, 400
    scoreboard_height = 40
    game = Game(width, height, scoreboard_height)
    game.run()

if __name__ == "__main__":
    main()