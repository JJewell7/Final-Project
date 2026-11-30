import pygame
import math

ARROW_SPEED = 10

class Bow(pygame.sprite.Sprite):
    def __init__(self,position):
        super().__init__()
        
        self.loaded_bow = pygame.image.load("bowArrow.png").convert_alpha()
        self.empty_bow = pygame.image.load("bow.png").convert_alpha()

        self.loaded_bow = pygame.transform.rotate(self.loaded_bow,135)
        self.empty_bow = pygame.transform.rotate(self.empty_bow,135)
        
        self.image = self.loaded_bow
        
        self.rect = self.image.get_rect(center=position)
        
        self.x = self.rect.centerx
        self.y = self.rect.centery
        self.vx = 0
        self.vy = 0
        
    def handle_event(self,event,camera_x,camera_y):
        if event.type == pygame.MOUSEBUTTONDOWN:
            degrees = self.get_angle(event.pos,camera_x,camera_y)
            rad_angle = math.radians(degrees)
            
            self.vy = -1*ARROW_SPEED*math.sin(rad_angle)
            self.vx = ARROW_SPEED*math.cos(rad_angle)
            print(f"Angle={degrees}, vx={self.vx}, vy={self.vy}")
     
         

        
    
    def get_angle(self,mouse_position, camera_x, camera_y):
                  
        player_x = self.rect.centerx
        player_y = self.rect.centery
            
        cursor_x = mouse_position[0] +camera_x
        cursor_y = mouse_position[1]+ camera_y
            
        delta_y=player_y - cursor_y # y values are flipped
        delta_x = cursor_x - player_x
            
        rad_angle = math.atan2(delta_y,delta_x)
        degrees = math.degrees(rad_angle)
        return degrees
    
    def draw(self,screen):
    
        screen.blit(self.image,self.rect)
        
         

        
    
   
        
            

