import pygame
import random

# Initialize pygame
pygame.init()

# Game Window
WIDTH, HEIGHT = 600, 500
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge the Blocks")

# Colors
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

# Player settings
player_size = 50
player = pygame.Rect(WIDTH // 2, HEIGHT - player_size - 10, player_size, player_size)
player_speed = 7

# Obstacle settings
obstacle_size = 30
obstacle_speed = 5
obstacles = []

# Game clock
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Score
score = 0

# Game Loop
running = True
while running:
    clock.tick(60)
    win.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += player_speed

    # Create obstacles
    if random.randint(1, 20) == 1:
        x_pos = random.randint(0, WIDTH - obstacle_size)
        obstacles.append(pygame.Rect(x_pos, 0, obstacle_size, obstacle_size))

    # Move obstacles
    for obstacle in obstacles[:]:
        obstacle.y += obstacle_speed
        if obstacle.colliderect(player):
            running = False  # Game over
        if obstacle.y > HEIGHT:
            obstacles.remove(obstacle)
            score += 1

    # Draw player and obstacles
    pygame.draw.rect(win, GREEN, player)
    for obstacle in obstacles:
        pygame.draw.rect(win, RED, obstacle)

    # Display score
    score_text = font.render(f"Score: {score}", True, BLACK)
    win.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()
print("Game Over! Final Score:", score)
