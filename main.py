import pygame 
print("hel")

pygame.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

# CREATE SCREEN GAME WINDOW
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('jumpy')

# set frame rate
clock = pygame.time.Clock()
FPS = 60

# Define COLORs 
WHITE = (255,255,255)

#load image
g_image = pygame.image.load('assets/g2.jpg').convert_alpha()
jumpy_image = pygame.image.load('assets/jumpy.png').convert_alpha()

# calculate scale factor 
g_w, g_h = g_image.get_size()

scale = min(SCREEN_WIDTH/g_w, SCREEN_HEIGHT /g_h)

new_w = int(g_w * scale)
new_h = int(g_h * scale)

# transform image with new scaling
g_image = pygame.transform.smoothscale(g_image, (new_w, new_h))

g_image_x = (SCREEN_WIDTH - new_w) //2
g_image_y = (SCREEN_HEIGHT - new_h) //2

g_rect = g_image.get_rect(topleft=(g_image_x, g_image_y))

#Gravity
GRAVITY = 0.8



# Player class 
class Player():
    def __init__(self,x,y):
        self.image = pygame.transform.scale(jumpy_image, (45,45))
        self.rect = self.image.get_rect(center= (x,y))
        self.flip = False
        self.gravity = 0.8
        self.vel_y = 0
        self.jump_force = -15
        self.on_ground = False

    def move(self):
        dx = 0
        dy = 0 

        #get the key 
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT]:
            dx = -10
            self.flip = True
            print(self.rect.left,"kety")
        if key[pygame.K_RIGHT]:
            dx = 10
            self.flip = False
            print(self.rect.left,"keys")
        
        if key[pygame.K_UP]:
            dy -=10

        if key[pygame.K_SPACE]:
            self.jump()
        

        # ensure player doesnt go off the window
        if self.rect.left + dx < g_rect.left:
            dx = g_rect.left - self.rect.left
            print(dx)
        
        if self.rect.right + dx > g_rect.right:
            dx = g_rect.right - self.rect.right 
            print(dx)

        # update ract position
        self.rect.x += dx
        self.rect.y += dy

    def update(self):
        self.vel_y += self.gravity
        self.rect.y += self.vel_y

        if self.rect.bottom >= g_rect.bottom:
            self.rect.bottom = g_rect.bottom
            self.vel_y = 0
            self.on_ground = True
        
    def jump(self):
        if self.on_ground:
            self.vel_y = self.jump_force
            self.on_ground = False

    def draw(self):
        img  = pygame.transform.flip(self.image, self.flip, False)
        screen.blit(img, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect,2)
        
    

jumpy_player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT-150)

run = True
while run:
    clock.tick(FPS)

    jumpy_player.move()
    jumpy_player.update()

    #Draw the G-image 
    screen.blit(g_image,(g_image_x,g_image_y))

    jumpy_player.draw()

    # event handler 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    # update the screen
    pygame.display.update()

pygame.quit()