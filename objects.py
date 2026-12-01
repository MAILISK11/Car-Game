import pygame
from random import  randint

class MainCar():#settings for main cars
    def __init__(self,player):
        self.player=player
        self.x=100
        if self.player==2:
                self.x-=-60
        self.y=250
        if self.player==2:
                self.y = -100
        self.image=pygame.Surface((28,14),pygame.SRCALPHA)
        self.sprite = pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Cars\suv_military.png')
        self.image.blit(self.sprite,(0,0))
        self.image = pygame.transform.rotozoom(self.image, 0, 1)
        self.rect=self.image.get_rect()
        self.rect.center=(self.x, self.y)
        self.speed=10
        if self. player==2:
            self.speed=0
        self.score=0
        
            
        
    def update(self,e):

        keys = pygame.key.get_pressed()

        if self.player==1:
            if keys[pygame.K_UP] and self.y>=14:
                self.y -= self.speed
            if keys[pygame.K_DOWN] and self.y<=486:
                self.y += self.speed
            self.rect.center=(self.x,self.y)
            self.score+=1
        if self.player==2:
            if keys[pygame.K_w] and self.y>=14:
                self.y -= self.speed
            if keys[pygame.K_s] and self.y<=486:
                self.y += self.speed
            self.rect.center=(self.x,self.y)
            self.score+=1

    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
    def explode(self):
        self.sprite = pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Cars\Explosion.png')
        self.image.blit(self.sprite,(0,0))
        self.speed=0
        
        
    def fix(self):
        self.sprite = pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Cars\suv_military.png')
        self.image.blit(self.sprite,(0,0))
        self.image = pygame.transform.rotozoom(self.image, 0, 1)
        if self.player==2:
            self.y=-100




class Background():#looping background
    def __init__(self,bg,):
        self.bc1= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (9).png')
        self.bc2= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (8).png')
        self.bc3= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (7).png')
        self.bc4= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (6).png')
        self.bc5= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (5).png')
        self.bc6= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (4).png')
        self.bc7= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (3).png')
        self.bc8= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (2).png')
        self.bc9= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image (1).png')
        self.bc10= pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Streets\Code_Generated_Image.png')
        self.bcn = 0
        self.bg=bg
        self.image = self.bc1
        self.rect=self.image.get_rect()
        
        
    def update(self,score):#checks which background to use
        if self.bcn%10==0:
            usedbc=self.bc1
        elif self.bcn%10==1:
            usedbc=self.bc2
        elif self.bcn%10==2:
            usedbc=self.bc3
        elif self.bcn%10==3:
            usedbc=self.bc4
        elif self.bcn%10==4:
            usedbc=self.bc5
        elif self.bcn%10==5:
            usedbc=self.bc6
        elif self.bcn%10==6:
            usedbc=self.bc7
        elif self.bcn%10==7:
            usedbc=self.bc8
        elif self.bcn%10==8:
            usedbc=self.bc9
        elif self.bcn%10==9:
            usedbc=self.bc10
        
        
        self.image = usedbc
        if score %3==0:
            self.bcn+=1
        
        
    def draw(self, screen):
        screen.blit(self.image)
        
class Scorecard():#sets up scorecard
    def __init__(self):
        self.font_fn = r'8bitOperatorPlus-Regular.ttf'
        self.title_font = pygame.font.Font(self.font_fn,30)
        self.title_surface = self.title_font.render("0",1,(255,255,255))
        self.title_rect=self.title_surface.get_rect()
        self.title_rect.center = (690,60)
    def update(self,score, highscore):
        self.title_surface = self.title_font.render(f"High:{str(highscore)}\nCurrent:{str(score)}",1,(255,255,255))
        self.title_rect=self.title_surface.get_rect()
        self.title_rect.center = (690,60)
    
    def draw(self,screen):

        screen.blit(self.title_surface, self.title_rect)
        
        
class Obstacle():#cars to avoid
    def __init__(self):
        self.x=800
        self.y=randint(0,500)
        self.image=pygame.Surface((28,14),pygame.SRCALPHA)
        self.sprite = pygame.image.load(r'kenney_pixel-vehicle-pack\PNG\Cars\transport.png')
        self.image.blit(self.sprite,(0,0))
        self.image = pygame.transform.rotozoom(self.image, 0, 1)
        self.rect=self.image.get_rect()
        self.rect.center=(self.x, self.y)
        self.speed=-7
        
    def update(self):
        self.x += self.speed
        self.rect.center=(self.x,self.y)
        if self.x <= -10:
            self.x=900
            self.y=randint(0,500)
            if self.speed >= -20:
                self.speed -=1
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        
class Title():#title settings
    def __init__(self,x,y,message):
        self.font_fn = r'8bitOperatorPlus-Regular.ttf'
        self.title_font = pygame.font.Font(self.font_fn,50)
        self.title_surface = self.title_font.render(message,1,(255,255,255))
        self.title_rect=self.title_surface.get_rect()
        self.title_rect.center = (x,y)
        
    def draw(self, screen):
        screen.blit(self.title_surface, self.title_rect)
