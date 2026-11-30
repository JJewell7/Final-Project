import pygame
ZOMBIE_SPEED = 1.5

#Creates Zombie Class
class Zombie(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        
        #Body Parts of Zombie from Spritesheet
        self.image = pygame.image.load("spritesheet_characters.png").convert_alpha()
        
        
        self.zom_head =(150,118,64,64)
        self.zom_body = (214,60,44,59)
        self.zom_arm = (254,119,28,66)
        self.zom_legs =(214,119,28,56)
        
        #Zombie Rectangle
        self.rect = pygame.Rect(x+8,y,85,161)
        
        #Zombie starting velocity and health
        self.vx=0
        self.vy = 0
        self.health = 3
    
    #Moves zombie based on where player is    
    def update(self,player):
        if player.rect.centerx> self.rect.centerx:
            self.vx = ZOMBIE_SPEED
            
        elif player.rect.centerx<self.rect.centerx:
            self.vx = -ZOMBIE_SPEED
                
        else:
            self.vx = 0
        
        if player.rect.centery> self.rect.centery:
            self.vy = ZOMBIE_SPEED
            
        elif player.rect.centery<self.rect.centery:
            self.vy = -ZOMBIE_SPEED
                
        else:
            self.vy = 0
        
        #Zombies rectangle = zombie        
        self.rect.x += self.vx
        self.rect.y += self.vy
    
    #Displays actual zombie    
    def draw (self,screen):
        x = self.rect.x-8
        y = self.rect.y
        
    #Draw 2 Zombie Legs
        screen.blit(self.image,(x+23,y+105),self.zom_legs)
        screen.blit(self.image,(x+48,y+105),self.zom_legs)
        
    #Draw Zombie Body
        screen.blit(self.image,(x+22,y+55),self.zom_body)
        
    #Draw 2 Zombie Arms
        screen.blit(self.image,(x+8,y+60),self.zom_arm)
        screen.blit(self.image,(x+65,y+60),self.zom_arm)
        
    #Draw Zombie Head
        screen.blit(self.image,(x+17,y),self.zom_head)
        
        


