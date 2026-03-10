import pygame
from settings import COLS, ROWS, CELL_SIZE, GREEN 

class Snake:

    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [(5, 5), (4, 5), (3, 5)]
        self.direction = (1, 0)
        self.grow = False

    def move(self):
        head = self.body[0]

        new_head = (
            head[0] + self.direction[0],
            head[1] + self.direction[1]
        )

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def change_direction(self, direction):
        if (direction[0] * -1, direction[1] * -1) != self.direction:
            self.direction = direction

    def eat(self):
        self.grow = True

    def collide_self(self):
        return self.body[0] in self.body[1:]

    def collide_wall(self):
        head = self.body[0]
        return not (0 <= head[0] < COLS and 0 <= head[1] < ROWS)

    def draw(self, screen):
        for segment in self.body:
            rect = pygame.Rect(
                segment[0] * CELL_SIZE,
                segment[1] * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )
            pygame.draw.rect(screen, GREEN, rect)