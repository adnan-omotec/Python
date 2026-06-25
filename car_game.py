import pygame
import random

pygame.init()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Player car class
class PlayerCar(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(r"C:/Users/Omotec 15/Desktop/MuhammedPython/PythonSyntax2/car-removebg-preview.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)  # Pixel-perfect collision
        self.speed = 0
        self.rect.x = SCREEN_WIDTH / 2 - self.rect.width / 2
        self.rect.y = SCREEN_HEIGHT - 10 -self.rect.height
        
    def update(self):
        self.rect.x += self.speed
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

# Enemy car class
class EnemyCar(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(r"C:/Users/Omotec 15/Desktop/MuhammedPython/PythonSyntax2/car-removebg-preview.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (100, 100))
        #self.image=pygame.transform.rotate(self.image,180)
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)  # Pixel-perfect collision
        self.speed = random.randint(1, 5)
        self.rect.x = random.randint(0, SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randint(-150, -100)  # start higher to give gap

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > SCREEN_HEIGHT:
            self.kill()

# Screen and clock
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# Groups
all_sprites = pygame.sprite.Group()
enemy_cars = pygame.sprite.Group()
player_car = PlayerCar()
all_sprites.add(player_car)

# Game loop variables
game_over = False
start_ticks = pygame.time.get_ticks()

while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_car.speed = -5
            elif event.key == pygame.K_RIGHT:
                player_car.speed = 5
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT and player_car.speed < 0:
                player_car.speed = 0
            elif event.key == pygame.K_RIGHT and player_car.speed > 0:
                player_car.speed = 0

    # Spawn enemy cars (with overlap prevention)
    if random.randint(0, 100) < 1:
        enemy_car = EnemyCar()
        if not pygame.sprite.spritecollide(enemy_car, enemy_cars, False, pygame.sprite.collide_mask):
            all_sprites.add(enemy_car)
            enemy_cars.add(enemy_car)

    # Update sprites
    all_sprites.update()

    # Pixel-perfect collision check with player
    if pygame.sprite.spritecollide(player_car, enemy_cars, False, pygame.sprite.collide_mask):
        font = pygame.font.Font(None, 72)
        game_over_text = font.render("Game Over", True, RED)
        screen.blit(game_over_text,
                    [SCREEN_WIDTH / 2 - game_over_text.get_width() / 2,
                     SCREEN_HEIGHT / 2 - game_over_text.get_height() / 2])
        pygame.display.flip()
        pygame.time.delay(5000)
        game_over = True
        continue

    # Drawing
    screen.fill(BLACK)
    all_sprites.draw(screen)

    # Score display
    seconds = (pygame.time.get_ticks() - start_ticks) // 1000
    font = pygame.font.Font(None, 36)
    score_text = font.render("Score: " + str(seconds), True, WHITE)
    screen.blit(score_text, [10, 10])

    # Update screen
    pygame.display.flip()
    clock.tick(60)

pygame.quit()