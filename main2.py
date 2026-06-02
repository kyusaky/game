import pygame

MAX_X = 1280
MAX_Y = 720

GREEN = (0,250,0)
BLACK = (0,0,0)
RED = (250,0,0)
WHITE = (255,255,255)

img = pygame.image.load("player.png")                       # !!!
speed = 0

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
    screen.fill(BLACK)
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()


    clock.tick(0)
    all_sprites.update()
    all_sprites.draw(screen)
    pygame.display.flip()