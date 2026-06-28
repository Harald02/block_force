import pygame
from sys import exit

# Initialize Pygame
pygame.init()

# Set up the game window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Block Force")
screen.fill('grey')  # Fill the screen with a color (e.g., grey)

# Set up the game clock
clock = pygame.time.Clock()

# Set up surface
player_width, player_height = 25, 25
test_surface = pygame.Surface((player_width, player_height))  # Create a surface for the player
test_surface.fill('black')  # Fill the surface with a color (e.g., black)

# Main game loop
while True:
    # Handle events
    for event in pygame.event.get():
        # Check for quit event
        if event.type == pygame.QUIT:
            # Quit the game
            pygame.quit()
            exit()

    screen.blit(test_surface, (WIDTH // 2 - player_width // 2, HEIGHT // 2 - player_height // 2))  # Draw the surface at the center of the screen

    # Fill the screen with a color (e.g., black)
    pygame.display.update()
    clock.tick(60)
