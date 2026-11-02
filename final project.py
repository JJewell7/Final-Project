import pygame
from player import Player
from badblock import BadBlock
pygame.init()
game_over_sound = pygame.mixer.Sound('bonk.mp3')

def quit_game():
    pygame.quit()
    exit(0)



screen = pygame.display.set_mode((640,640))
pygame.display.set_caption("LAB 9")


myfont = pygame.font.Font("Game Bubble.ttf",85)
text = myfont.render("Block Bash!", True, (238,40,138))
text_rect = text.get_rect()
text_rect.center = (320,320)
print(text_rect)

myfont = pygame.font.Font("Game Bubble.ttf",30)
text2 = myfont.render("Press Spacebar to Begin", True, (238,40,138))
text2_rect = text2.get_rect()
text2_rect.center = (320,380)
print(text2_rect)

player=Player(0,0)
badblock = BadBlock(320,320)

#Game Intro

running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
        
    screen.fill((33,52,139))
    screen.blit(text,text_rect)
    screen.blit(text2,text2_rect)
            
    pygame.display.flip()
    
    
running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
            
        player.handle_event(event)
        
    player.update()
    
    screen.fill((37,173,105))
    player.draw(screen)
    badblock.draw(screen)
    
    
    pygame.display.flip()
    
    if player.rect.colliderect(badblock.rect):
        game_over_sound.play()
        print("Game Over")
        running = False

running = True
while running:
    
    for event in  pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
            
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
    
           
    text3 = myfont.render("Game Over!", True, (0,0,0))
    text3_rect = text3.get_rect()
    text3_rect.center = (320,320)
    print(text3_rect)

    text4 = myfont.render("Press Spacebar to Exit", True, (0,0,0))
    text4_rect = text4.get_rect()
    text4_rect.center = (320,380)
    print(text4_rect)
    
    screen.fill((255,0,0))
    screen.blit(text3,text3_rect)
    screen.blit(text4, text4_rect)
    
    pygame.display.flip()
    
   
        
pygame.quit()

Displaying lab9.py.