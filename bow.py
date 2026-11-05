import pygame
import math

ARROW_SPEED = 5

class Bow(pygame.sprite.Sprite):
    def __init__(self,position):
        super().__init__()
        
        self.orig_image = pygame.image.load("bowArrow.png").convert_alpha()
        self.image = self.orig_image
        self.rect = self.image.get_rect(center=position)
        
        self.x = self.rect.centerx
        self.y = self.rect.centery
        self.vx = 0
        self.vy = 0   
    
    def draw(self,screen):
    
        screen.blit(self.image,self.rect)
        
    def handle_event(self,event):
        if event.type == pygame.MOUSEMOTION:
            degrees = self.get_angle(event.pos)
            rad_angle = math.radians(degrees)
            
            self.vy = -1*ARROW_SPEED*math.sin(rad_angle)
            self.vx = ARROW_SPEED*math.cos(rad_angle)
            self.image = pygame.transform.rotate(self.orig_image,degrees)
            self.rect = self.image.get_rect(center=(self.x,self.y))
            print(f"Angle={degrees}, vx={self.vx}, vy={self.vy}")
     

        
    
    def get_angle(self,mouse_position):
                  
        player_x = self.rect.centerx
        player_y = self.rect.centery
            
        cursor_x = mouse_position[0]
        cursor_y = mouse_position[1]
            
        delta_y=player_y - cursor_y # y values are flipped
        delta_x = cursor_x - player_x
            
        rad_angle = math.atan2(delta_y,delta_x)
        degrees = math.degrees(rad_angle)
        return degrees
        
            

