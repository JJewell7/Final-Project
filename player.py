import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x,y):
        super().__init__()
        
        self.image = pygame.image.load("spritesheet_characters.png").convert_alpha()
        
        
        self.head =(86,146,64,64)
        self.body = (210,182,44,59)
        self.arm = (276,0,28,66)
        self.legs =(214,119,28,56)
        
        self.rect = pygame.Rect(x,y,64,96)
        
        self.vx = 0
        self.vy = 0
        
    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        
    def draw (self,screen):
        x = self.rect.x
        y = self.rect.y
        
        screen.blit(self.image,(x+16,y),self.head)
        screen.blit(self.image,(x+16,y+30),self.body)
        screen.blit(self.image,(x,y+32),self.arm)
        screen.blit(self.image,(x+16,y+60),self.legs)
        
    
    
    
        
        
    