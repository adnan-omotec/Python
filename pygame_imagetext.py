import pygame
from random import randint

pygame.init()

# Create screen
screen = pygame.display.set_mode([500, 500])  # creates a screen with the said size
clock = pygame.time.Clock()

# Creating the circle class
class Circle():
    def __init__(self):
        self.x = randint(-50, 500)
        self.y = randint(0, 500)
        self.r = randint(10, 50)
        self.color = (randint(0, 255), randint(0, 255), randint(0, 255))

    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.r)

# Creating circle objects using the Circle class
c1 = Circle()
c2 = Circle()
c3 = Circle()
c4 = Circle()
c5 = Circle()

# Game loop
running = True
while running:
    screen.fill((0, 0, 0))  # clear screen

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw all circles
    c1.draw()
    c2.draw()
    c3.draw()
    c4.draw()
    c5.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()