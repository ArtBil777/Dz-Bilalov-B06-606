import pygame
import random
pygame.init()
WIDTH = 600
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Лови яблоки")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 60)
class Basket:
    def __init__(self):
        self.width = 100
        self.height = 25
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - 60
        self.speed = 400
    def move(self, direction, dt):
        self.x += direction * self.speed * dt
        self.x = max(0, min(WIDTH - self.width, self.x))
    def draw(self):
        pygame.draw.rect(
            screen, (30, 100, 220),
            (self.x, self.y, self.width, self.height)
        )
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
class Apple:
    def __init__(self):
        self.radius = 15
        self.reset()
    def reset(self):
        self.x = random.randint(self.radius, WIDTH - self.radius)
        self.y = -self.radius
        self.speed = random.randint(150, 250)
    def move(self, dt):
        self.y += self.speed * dt
    def draw(self):
        pygame.draw.circle(
            screen, (220, 30, 30),
            (int(self.x), int(self.y)), self.radius
        )
    def get_rect(self):
        return pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )
def new_game():
    basket = Basket()
    apple = Apple()
    score = 0
    lives = 3
    game_over = False
    return basket, apple, score, lives, game_over
def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))
basket, apple, score, lives, game_over = new_game()
running = True
while running:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_r:
                basket, apple, score, lives, game_over = new_game()
    if not game_over:
        keys = pygame.key.get_pressed()
        direction = 0
        if keys[pygame.K_LEFT]:
            direction = -1
        if keys[pygame.K_RIGHT]:
            direction = 1
        basket.move(direction, dt)
        apple.move(dt)
        if basket.get_rect().colliderect(apple.get_rect()):
            score += 1
            apple.reset()
        elif apple.y - apple.radius > HEIGHT:
            lives -= 1
            apple.reset()
        if lives == 0:
            game_over = True
    screen.fill((230, 240, 255))
    basket.draw()
    apple.draw()
    draw_text(f"Score: {score}", font, (0, 0, 0), 20, 20)
    draw_text(f"Lives: {lives}", font, (0, 0, 0), 450, 20)
    if game_over:
        text = big_font.render("GAME OVER", True, (200, 0, 0))
        screen.blit(
            text,
            (WIDTH // 2 - text.get_width() // 2, 200)
        )
        restart_text = font.render(
            "Press R to restart", True, (0, 0, 0)
        )
        screen.blit(
            restart_text,
            (WIDTH // 2 - restart_text.get_width() // 2, 270)
        )
    else:
        draw_text(
            "Use LEFT and RIGHT arrows",
            font, (0, 0, 0), 150, HEIGHT - 35
        )
    pygame.display.flip()
pygame.quit()