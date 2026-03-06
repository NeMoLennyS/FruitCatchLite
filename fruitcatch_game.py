
import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("FruitCatch Lite")

clock = pygame.time.Clock()

basket = pygame.Rect(WIDTH//2 - 40, HEIGHT - 60, 80, 20)
basket_speed = 7

fruits = []
fruit_size = 20
spawn_timer = 0

score = 0
font = pygame.font.SysFont(None, 36)

def spawn_fruit():
    x = random.randint(0, WIDTH - fruit_size)
    fruits.append(pygame.Rect(x, -fruit_size, fruit_size, fruit_size))

def draw():
    screen.fill((30, 30, 40))

    pygame.draw.rect(screen, (200, 200, 50), basket)

    for fruit in fruits:
        pygame.draw.circle(screen, (220, 50, 50), fruit.center, fruit_size//2)

    score_text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(score_text, (10, 10))

running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        basket.x -= basket_speed
    if keys[pygame.K_RIGHT]:
        basket.x += basket_speed

    basket.x = max(0, min(WIDTH - basket.width, basket.x))

    spawn_timer += 1
    if spawn_timer > 30:
        spawn_timer = 0
        spawn_fruit()

    for fruit in fruits[:]:
        fruit.y += 5

        if fruit.colliderect(basket):
            fruits.remove(fruit)
            score += 1

        elif fruit.y > HEIGHT:
            fruits.remove(fruit)

    draw()
    pygame.display.flip()

pygame.quit()
sys.exit()
