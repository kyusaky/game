import pygame 
MAX_X = 1280
MAX_Y = 720
GREEN = (0,250,0)
BLACK = (0,0,0)
RED = (250,0,0)
WHITE = (255,255,255)
player_speed = 5
player_x = 150

pygame.display.set_caption("Название проекта")
icon = pygame.image.load('images/icon.png')
pygame.display.set_icon(icon)
speed = 0
img = pygame.image.load("player_right1.png") 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = img
        self.image.set_colorkey(WHITE)                        
        self.rect = self.image.get_rect()
        self.rect.center = (MAX_X / 2, MAX_Y / 2)

    def update(self):
        self.rect.x += speed    
        if self.rect.left > MAX_X:
            self.rect.right = 0
pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((MAX_X,MAX_Y))
pygame.display.set_caption('PyGame!')
clock = pygame.time.Clock()
all_sprites = pygame.sprite.Group()
player = Player()
all_sprites.add(player)
            
while True:
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
        pygame.image.load('player_left1.png')
    elif keys[pygame.K_RIGHT]:
        player_x += player_speed
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        clock.tick(0)
    all_sprites.update()
    all_sprites.draw(screen)
    pygame.display.flip()
            