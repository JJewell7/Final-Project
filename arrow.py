import pygame
import math


class Arrow(pygame.sprite.Sprite):
    def __init__(self,position,vx,vy):
        super().__init__()
        
        self.image = pygame.image.load("spritesheet_items.png")
        self.arrow = (768,768,128,128)
        self.rect = pygame.Rect(0,0,128,128)
        
        
        self.rect.center = position
        
        self.x = self.rect.centerx
        self.y = self.rect.centery
        self.vx = vx
        self.vy = vy     
    
    def draw(self,screen):
    
        screen.blit(self.image,self.rect.topleft,self.arrow)
        
         
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.centerx=int(self.x)
        self.rect.centery=int(self.y) #move actual player
        
        if (self.rect.right < 0 or self.rect.left > 640
            or self.rect.bottom < 0 or self.rect.top > 640):
            self.kill()
    
     
        
            

