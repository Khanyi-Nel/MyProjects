import pygame
import random
from settings import CELL_SIZE, COLS, ROWS, RED

class Apple:
    
    def __init__(self):
        self.position = (0, 0)

    def spawn(self, snake_body):
        while True:
            pos = (
                random.randint(0, COLS - 1),
                random.randint(0, ROWS - 1)
            )

            # Make sure apple doesn't spawn on the snake
            if pos not in snake_body:
                self.position = pos
                break

    def draw(self, screen):
        rect = pygame.Rect(
            self.position[0] * CELL_SIZE,
            self.position[1] * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )

        pygame.draw.rect(screen, RED, rect)