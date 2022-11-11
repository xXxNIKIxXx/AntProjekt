# Simple pygame program

# Import and initialize the pygame library
import pygame
from pygame.locals import *
import random

pygame.init()

clock = pygame.time.Clock()

# Set up the drawing window
screen = pygame.display.set_mode([500, 500])

# Initialize Text
pygame.font.init()
font = pygame.font.SysFont('Arial', 20)

# Some Variables for setup
colorRed = (255, 0, 0)
colorBlue = (0, 0, 255)

# Setting start variables
player_x = 300
player_y = 300

target_x = 50
target_y = 50

points = 0


# Run until the user asks to quit
running = True
while running:

    # Set Framerate to 60 FPS
    clock.tick(60)

    # Did the user click the window close button?
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player Controls
    keys=pygame.key.get_pressed()
    if keys[K_LEFT]:
        player_x -= 2
    if keys[K_RIGHT]:
        player_x += 2
    if keys[K_UP]:
        player_y -= 2
    if keys[K_DOWN]:
        player_y += 2

    # Fill the background with white
    screen.fill((255, 255, 255))

    # Define target and player rectangle
    target = pygame.Rect(target_x, target_y, 25, 25)
    player = pygame.Rect(player_x, player_y, 10, 10)

    # Check collision between target and player
    collide = target.colliderect(player)
    if collide == True:
        # Add a point and change target position
        # if player reaches target
        points += 1
        target_x = random.randint(50, 450)
        target_y = random.randint(50, 450)

    # Draw target in blue
    pygame.draw.rect(screen, colorBlue, target)

    # Draw player in Red
    pygame.draw.rect(screen, colorRed, player)

    # Draw Text
    text_surface = font.render("Points: %i"%points, False, (0, 0, 0))
    screen.blit(text_surface, (20, 0))

    # Flip the display
    pygame.display.flip()

# Done! Time to quit.
pygame.quit()