import pygame
pygame.mixer.init(frequency=22050, size=-16, channels=2)
pygame.init()
clock = pygame.time.Clock()
MAX_X = 1280
MAX_Y = 720
GREEN = (0,250,0)
BLACK = (0,0,0)
RED = (250,0,0)
WHITE = (255,255,255)
pygame.display.set_caption("Название проекта")
icon = pygame.image.load('images/icon.png')
pygame.display.set_icon(icon)
speed = 0
bg = pygame.image.load('images/font.jpg')
# White = (0,0,0)
img = pygame.image.load('player_right1.png')
img2 = pygame.image.load('player_right2.png')
img3 = pygame.image.load('player_right3.png')
img4 = pygame.image.load('player_right4.png')
walk_right = [img, img2,img3, img4]
walk_left = [
    pygame.image.load('player_left1.png'), 
    pygame.image.load('player_left2.png'), 
    pygame.image.load('player_left3.png'), 
    pygame.image.load('player_left4.png'), 
    ]
count = 0
screen_x = 0
player_speed = 5
player_x = 150
bg_sound = pygame.mixer.Sound('aydio/0062.mp3')
bg_sound.play()
run = True
class Player(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = walk_right
        self.image = img
        self.image.set_colorkey(WHITE)
        # self.image = img
        self.image2 = walk_left
        self.image2 = img2
        self.image2.set_colorkey(WHITE) 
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
while run:
    screen.blit(bg, (0, 0))
    screen.blit(screen, (screen_x + 1000, 0))
    screen.blit(walk_right[count], (150,100))
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        player_x -= player_speed
        # screen.blit(,(160,100))
        count += 1
        if count == 1:
            screen.blit(img, (160, 100))
            count = 0  
        # screen.blit(img,(160,100))  
                          
    elif keys[pygame.K_RIGHT]:
        player_x += player_speed
        
        if count == 3:
            count = 0
        else: 
            count += 1
    # screen_x +=2
    # if screen_x == -618:
    #     screen_x = 0
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
    clock.tick(10)

            