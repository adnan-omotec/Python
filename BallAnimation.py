import pygame
from random import randint

pygame.init()

screen=pygame.display.set_mode([500,500])
clock=pygame.time.Clock()

#Creating base parent class

class Circle():
    def __init__(self):
        self.x = randint(0,50)
        self.y = randint(0,50)
        self.r = randint(10,50)
        self.color = (randint(0,255),randint(0,255),randint(0,255))
        self.x_speed = randint(-2,2)
        self.y_speed = randint(-2,2)
    def move(self):
        self.x = self.x+self.x_speed
        self.y = self.y+self.y_speed

#for fastCircle
class FastCircle(Circle):
    def __init__(self):
        super().__init__()

    #redefining the move() method
    def move(self):
        self.x = self.x + (self.x_speed*2)   
        self.y = self.y + (self.y_speed*2)

    # drawing circles with thin edge
    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x,self.y),self.r,2)

#Inhereting from the Parent circles class and creating the child class for Slowcircle
class SlowCircle(Circle):
    def __init__(self):
        super().__init__()
    # drawing circles with thin edge
    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x,self.y),self.r)

#List to store all the circles
cir=[ ]

#Creating FastCircles and adding them to the list

for i in range(5):
    cir.append(FastCircle())

#Creating SlowCircles and adding them to the list
for i in range(5):
    cir.append(SlowCircle())

run = True
while run:
    for event in pygame. event.get():
        if event.type == pygame.QUIT:
            run=False
    screen.fill((255,255,255))

    #Creating individual circle objects using the draw method
    for i in range(10):        
        cir[i].draw()
        cir[i].move()
    pygame.display.flip()

    clock.tick(30)
pygame.quit()