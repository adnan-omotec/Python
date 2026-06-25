import pygame
pygame.init()

screen = pygame.display.set_mode([500,500])
pygame.display.set_caption("My First Game")
running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        pygame.draw.circle(screen,(0,255,255),(250,250),75)
        pygame.display.flip()
pygame.quit()

