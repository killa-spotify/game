import pygame
import random
import sys

# Initialize pygame
pygame.init()
pygame.mixer.init()

# Load background music
pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)  # Loop forever

# Screen settings
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()
FPS = 10

# Fonts
font = pygame.font.SysFont("arial", 28)
big_font = pygame.font.SysFont("arial", 52)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


def draw_text(text, font, color, x, y):
    text_surface = font.render(text, True, color)
    rect = text_surface.get_rect(center=(x, y))
    screen.blit(text_surface, rect)


def start_menu():
    while True:
        screen.fill(BLACK)
        draw_text("SNAKE GAME", big_font, GREEN, WIDTH // 2, HEIGHT // 3)
        draw_text("Press ENTER to Start", font, WHITE, WIDTH // 2, HEIGHT // 2)
        draw_text("Press ESC to Quit", font, WHITE, WIDTH // 2, HEIGHT // 2 + 40)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def game_over(score):
    while True:
        screen.fill(BLACK)
        draw_text("GAME OVER", big_font, RED, WIDTH // 2, HEIGHT // 3)
        draw_text(f"Score: {score}", font, WHITE, WIDTH // 2, HEIGHT // 2)
        draw_text("Press ENTER to Restart", font, WHITE, WIDTH // 2, HEIGHT // 2 + 40)
        draw_text("Press ESC to Quit", font, WHITE, WIDTH // 2, HEIGHT // 2 + 80)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def main_game():
    snake = [(10, 10), (9, 10), (8, 10)]
    direction = RIGHT
    score = 0

    food = (
        random.randint(0, (WIDTH // CELL_SIZE) - 1),
        random.randint(0, (HEIGHT // CELL_SIZE) - 1)
    )

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != DOWN:
                    direction = UP
                elif event.key == pygame.K_DOWN and direction != UP:
                    direction = DOWN
                elif event.key == pygame.K_LEFT and direction != RIGHT:
                    direction = LEFT
                elif event.key == pygame.K_RIGHT and direction != LEFT:
                    direction = RIGHT

        # Move snake
        head_x, head_y = snake[0]
        dx, dy = direction
        new_head = (head_x + dx, head_y + dy)

        # Wall collision
        if (new_head[0] < 0 or new_head[0] >= WIDTH // CELL_SIZE or
                new_head[1] < 0 or new_head[1] >= HEIGHT // CELL_SIZE):
            return score

        # Self collision
        if new_head in snake:
            return score

        snake.insert(0, new_head)

        # Eat food
        if new_head == food:
            score += 1
            food = (
                random.randint(0, (WIDTH // CELL_SIZE) - 1),
                random.randint(0, (HEIGHT // CELL_SIZE) - 1)
            )
        else:
            snake.pop()

        # Draw everything
        screen.fill(BLACK)

        for x, y in snake:
            pygame.draw.rect(
                screen, GREEN,
                (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            )

        pygame.draw.rect(
            screen, RED,
            (food[0] * CELL_SIZE, food[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.update()


# Main loop
while True:
    start_menu()
    final_score = main_game()
    game_over(final_score)

