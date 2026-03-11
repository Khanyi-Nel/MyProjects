import os
os.environ['SDL_AUDIODRIVER'] = 'dummy'
os.environ['XDG_RUNTIME_DIR'] = '/tmp'
import pygame
from snake import Snake
from apple import Apple
from settings import *  # Ensure WINDOW_WIDTH, WINDOW_HEIGHT, TURQUOISE, etc. are defined

pygame.init()

# Set up the screen
screen = pygame.display.set_mode((WINDOW_WIDTH[400], WINDOW_HEIGHT[600]))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Create game objects
snake = Snake()
apple = Apple()
apple.spawn(snake.body)

running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                snake.change_direction((0, -1))
            elif event.key == pygame.K_DOWN:
                snake.change_direction((0, 1))
            elif event.key == pygame.K_LEFT:
                snake.change_direction((-1, 0))
            elif event.key == pygame.K_RIGHT:
                snake.change_direction((1, 0))

    # Move the snake
    snake.move()

    # Check collision with apple
    if snake.body[0] == apple.position:
        snake.eat()
        apple.spawn(snake.body)

    # Check game over conditions
    if snake.collide_wall() or snake.collide_self():
        snake.reset()

    # Draw everything
    screen.fill(TURQUOISE)
    snake.draw(screen)
    apple.draw(screen)

    # Update display
    pygame.display.update()

    # Control game speed
    clock.tick(10)

pygame.quit()