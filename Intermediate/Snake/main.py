import pygame
from snake import Snake
from apple import Apple
from settings import *

pygame.init()

# Set up screen
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

snake = Snake()
apple = Apple()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Add controls here (up, down, left, right)

    snake.move()  # move snake
    # Check collisions with apple here

    # Draw everything
    screen.fill(TURQUOISE)
    snake.draw(screen)
    apple.draw(screen)

    pygame.display.update()
    clock.tick(10)

pygame.quit()
