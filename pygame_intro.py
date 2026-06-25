import pygame
pygame.init()

screen=pygame.display.set_mode([500,500])

running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    pygame.draw.circle(screen,(0,0,255),(350,350),75)
    pygame.display.flip()
pygame.quit()