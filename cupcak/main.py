import pygame
import sys

# --- setup ---
pygame.init()
WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cupcake Clicker 🧁")

# colors
PINK = (255, 200, 220)
BLACK = (0, 0, 0)

# font
font = pygame.font.SysFont(None, 36)

# load cupcake image
cupcake_img = pygame.image.load("assets/cupcake.png").convert_alpha()

# base sizes
NORMAL_SIZE = 100
HOVER_SIZE = 120

cupcake_size = NORMAL_SIZE
cupcake_img_scaled = pygame.transform.scale(cupcake_img, (cupcake_size, cupcake_size))

cupcake_x = WIDTH // 2
cupcake_y = HEIGHT // 2

# score
score = 0

clock = pygame.time.Clock()

# --- game loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            cupcake_rect = cupcake_img_scaled.get_rect(center=(cupcake_x, cupcake_y))

            if cupcake_rect.collidepoint(mouse_x, mouse_y):
                score += 1

    # hover detection
    mouse_x, mouse_y = pygame.mouse.get_pos()
    cupcake_rect = cupcake_img_scaled.get_rect(center=(cupcake_x, cupcake_y))

    if cupcake_rect.collidepoint(mouse_x, mouse_y):
        cupcake_size = HOVER_SIZE
    else:
        cupcake_size = NORMAL_SIZE

    cupcake_img_scaled = pygame.transform.scale(
        cupcake_img, (cupcake_size, cupcake_size)
    )

    # draw
    screen.fill((255, 182, 193))

    cupcake_rect = cupcake_img_scaled.get_rect(center=(cupcake_x, cupcake_y))
    screen.blit(cupcake_img_scaled, cupcake_rect)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (20, 20))

    pygame.display.flip()
    clock.tick(60)
