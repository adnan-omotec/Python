import pygame
import sys

pygame.init()

clock = pygame.time.Clock()
screen = pygame.display.set_mode([500, 500])

user_text = ''
input_rect = pygame.Rect(200, 200, 140, 32)

running = True
while running:
    screen.fill((255, 255, 255))  # white background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.draw.rect(screen, (0, 0, 0), input_rect, 2)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()