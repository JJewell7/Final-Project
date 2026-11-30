import pygame
import math

PLAYER_SPEED =5

#Creates Player Class
class Player(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        
        #Body Parts of Player from Spritesheet
        self.image = pygame.image.load("spritesheet_characters.png").convert_alpha()
        
        
        self.head =(86,146,64,64)
        self.body = (210,182,44,59)
        self.arm = (276,0,28,66)
        self.legs =(214,119,28,56)
        
        #Players Rectangle
        self.rect = pygame.Rect(x+8,y,85,161)
        
        #Starting velocity and health
        self.vx = 0
        self.vy = 0
        self.health=5
    
    #WASD Player Movement
    def handle_event(self,event):
        
        if event.type == pygame.KEYDOWN:
            
            if event.key == pygame.K_w:
                self.vy= - PLAYER_SPEED
                
            if event.key == pygame.K_s:
                self.vy= PLAYER_SPEED
                
            if event.key == pygame.K_a:
                self.vx= - PLAYER_SPEED
                
            if event.key == pygame.K_d:
                self.vx= PLAYER_SPEED
        
        #Movement is stopped when WASD released        
        if event.type == pygame.KEYUP:
            
            if event.key == pygame.K_w:
                self.vy= 0
                
            if event.key == pygame.K_s:
                self.vy= 0
                
            if event.key == pygame.K_a:
                self.vx= 0
                
            if event.key == pygame.K_d:
                self.vx= 0
    #Updates player position in world using velocity
    # Keeps player in the world boundaires
    def update(self, WORLD_X, WORLD_Y):
        self.rect.x += self.vx
        self.rect.y += self.vy
        
        if self.rect.left <0:
            self.rect.left=0
            
        if self.rect.right > WORLD_X:
            self.rect.right = WORLD_X
            
        if self.rect.top <0:
            self.rect.top=0
            
        if self.rect.bottom > WORLD_Y:
            self.rect.bottom = WORLD_Y
    
    #Displays the actual player    
    def draw (self,screen):
        x = self.rect.x-8
        y = self.rect.y
        
        #Draw 2 Legs
        screen.blit(self.image,(x+23,y+105),self.legs)
        screen.blit(self.image,(x+48,y+105),self.legs)
        
        #Draw Body
        screen.blit(self.image,(x+22,y+55),self.body)
        
        #Draw 2 Arms
        screen.blit(self.image,(x+8,y+60),self.arm)
        screen.blit(self.image,(x+65,y+60),self.arm)
        
        #Draw Head
        screen.blit(self.image,(x+17,y),self.head)
        
        

        
        
        
    
    
    
        
        
    