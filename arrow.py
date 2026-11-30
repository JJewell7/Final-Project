import pygame
import math

#Creates arrow class
class Arrow(pygame.sprite.Sprite):
    def __init__(self,position,vx,vy):
        super().__init__()
        
        #Load Arrow from spritesheet
        self.image = pygame.image.load("spritesheet_items.png").convert_alpha()
        self.arrow = (768,768,128,128)
        
        self.orig_image = self.image.subsurface(self.arrow).copy()
        self.image = self.orig_image
        self.rect = pygame.Rect(0,0,128,128)
        
        
        self.rect.center = position
        
        #Storing arrow position and velocity
        self.x = self.rect.centerx
        self.y = self.rect.centery
        self.vx = vx
        self.vy = vy
        
        #Rotates arrow to face where its traveling
        degrees = math.degrees(math.atan2(self.vy,self.vx))
        self.image = pygame.transform.rotate(self.orig_image,-degrees -45)
        self.rect=self.image.get_rect(center=position)
    
    #Display actual arrow
    def draw(self,screen):
    
        screen.blit(self.image,self.rect)
        
         
    #Moves arrow
    def update(self, WORLD_X, WORLD_Y):
        self.x += self.vx
        self.y += self.vy
        self.rect.centerx=int(self.x)
        self.rect.centery=int(self.y) 
        
        #Arrows removes itself as it leaves world
        if (self.rect.right < 0 or self.rect.left > WORLD_X
            or self.rect.bottom < 0 or self.rect.top > WORLD_Y):
            self.kill()
    
     
        
            

