import pygame
import time
import random
pygame.font.init()

# Window setup
WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodge")

# Load background image (fallback to black if not found)
try:
    BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH, HEIGHT))
except:
    print("bg.jpeg not found, using black background")
    BG = None

# Player settings
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60
PLAYER_VEL = 5

# Star settings
STAR_WIDTH = 10
STAR_HEIGHT = 20
STAR_VEL = 3

# Font
FONT = pygame.font.SysFont("comicsans", 30)

# Draw function
def draw(player, elapsed_time, stars):
    if BG:
        WIN.blit(BG, (0, 0))
    else:
        WIN.fill((0, 0, 0))  # fallback black background

    # Draw elapsed time
    time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1, "white")
    WIN.blit(time_text, (10, 10))

    # Draw player
    pygame.draw.rect(WIN, "red", player)

    # Draw stars
    for star in stars:
        pygame.draw.rect(WIN, "white", star)

    pygame.display.update()

# Main game loop
def main():
    run = True
    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
    clock = pygame.time.Clock()
    start_time = time.time()
    elapsed_time = 0

    star_add_increment = 2000
    star_count = 100
    stars = []
    hit = False

    while run:
        star_count += clock.tick(60)  # control FPS
        elapsed_time = time.time() - start_time

        # Add new stars periodically
        if star_count > star_add_increment:
            for _ in range(3):
                star_x = random.randint(0, WIDTH - STAR_WIDTH)
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
                stars.append(star)
            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break

        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL
        if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <= WIDTH:
            player.x += PLAYER_VEL

        # Update stars and check collisions
        for star in stars[:]:
            star.y += STAR_VEL
            if star.y > HEIGHT:
                stars.remove(star)
            elif star.colliderect(player):
                stars.remove(star)
                hit = True
                break

        # Player hit
        if hit:
            WIN.fill((0, 0, 0))
            lost_text = FONT.render("You Lost!", 1, "white")
            WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(4000)
            break

        draw(player, elapsed_time, stars)

    pygame.quit()
    input("Press Enter to exit...")  # Keeps terminal open if run by double-clicking

if __name__ == "__main__":
    main()
