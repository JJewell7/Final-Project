import pygame
import random
from bow import Bow, ARROW_SPEED
from arrow import Arrow
from player import Player
from zombie import Zombie

pygame.init()

def quit_game():
    pygame.quit()
    exit(0)

clock = pygame.time.Clock()
SCREEN_X = 640
SCREEN_Y = 640
WORLD_X = 1280
WORLD_Y = 1280
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
world = pygame.Surface((WORLD_X, WORLD_Y))

 
pygame.display.set_caption("Archer Apocalypse")


myfont = pygame.font.Font("ARMY RUST.ttf",80)
text = myfont.render("Archer Apocalypse", True, (41,143,49))
text_rect = text.get_rect()
text_rect.center = (320,320)
print(text_rect)

myfont = pygame.font.Font("ARMY RUST.ttf",30)
text2 = myfont.render("Press Spacebar to Begin!", True, (41,143,49))
text2_rect = text2.get_rect()
text2_rect.center = (320,380)
print(text2_rect)

running =True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        
        if event.type ==pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running =False
            
    screen.fill((125,95,49))
    screen.blit(text,text_rect)
    screen.blit(text2, text2_rect)
    
    pygame.display.flip()
    clock.tick(60)

#Game Intro
running = True
player = Player(200,300)
zombie = Zombie(400,300)
zombie_alive = True

bow =Bow((player.rect.left,player.rect.y+105))

arrows=pygame.sprite.Group()

arrow_count = 10
arrow_sound = pygame.mixer.Sound("arrow_sound.mp3")
kill_count = 0


arrow_pic = pygame.image.load("arrow.png").convert_alpha()
arrow_pic=pygame.transform.scale(arrow_pic,(64,64))

generated_arrows = []

for i in range(5):
    arrow_x = random.randint(0,WORLD_X - 64)
    arrow_y = random.randint(0,WORLD_Y -64)
    
    arrow_rect = pygame.Rect(arrow_x,arrow_y, 64,64)
    generated_arrows.append(arrow_rect)

arrow_font = pygame.font.Font("ARMY RUST.ttf", 30)

heart_pic = pygame.image.load("heart.png")
heart_pic.set_colorkey((255,0,255))
heart_pic = pygame.transform.scale(heart_pic,(40,40))

last_damage = -1000
damage_cooldown = 1000


terrain = pygame.image.load("spritesheet_tiles.png").convert_alpha()
dark_grass = (640,128,128,128)
light_grass = (768,128,128,128)



camera_x = 0
camera_y=0

pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        player.handle_event(event)
        bow.handle_event(event, camera_x,camera_y)
       
       
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if arrow_count >0:
                arrow_x = bow.x + (bow.vx/ARROW_SPEED) *64
                arrow_y = bow.y +(bow.vy/ARROW_SPEED) *64
                arrow = Arrow((arrow_x,arrow_y),bow.vx,bow.vy)
                arrows.add(arrow)
                
                arrow_count -=1
                arrow_sound.play()
            
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running=False
            
    arrows.update(WORLD_X,WORLD_Y)
    player.update(WORLD_X, WORLD_Y)
    
    for arrow_rect in generated_arrows[:]:
        if player.rect.colliderect(arrow_rect):
            arrow_count +=1
            generated_arrows.remove(arrow_rect)
        
            while True:
                arrow_x = random.randint(0,WORLD_X-64)
                arrow_y = random.randint(0,WORLD_Y -64)
            
                new_arrow = pygame.Rect(arrow_x, arrow_y, 64,64)
            
                if not new_arrow.colliderect(player.rect):
                    generated_arrows.append(new_arrow)
                    break
    
    camera_x = player.rect.centerx - int(SCREEN_X /2)
    camera_y = player.rect.centery -int(SCREEN_Y /2)
    
    if camera_x <0:
        camera_x = 0
    
    if camera_y <0:
        camera_y = 0
    
    if camera_x > WORLD_X - SCREEN_X:
        camera_x = WORLD_X - SCREEN_X
        
    if camera_y > WORLD_Y - SCREEN_Y:
        camera_y = WORLD_Y - SCREEN_Y

    
    if zombie_alive:
        zombie.update(player)
        
        if player.rect.colliderect(zombie.rect):
            current_time = pygame.time.get_ticks()
            
            if current_time- last_damage>= damage_cooldown:
                player.health -=1
                last_damage = current_time
                
    if player.health <= 0:
        running = False
    
    if zombie_alive:  
        for arrow in arrows:
            if arrow.rect.colliderect(zombie.rect):
                zombie.health -= 1
                arrow.kill()
                
                if zombie.health <= 0:
                    zombie_alive = False
                    kill_count +=1
                
                    while True:
                        zombie_x=random.randint(0,WORLD_X -93)
                        zombie_y = random.randint(0,WORLD_Y - 161)
                    
                        zombie = Zombie(zombie_x,zombie_y)
                    
                        if not zombie.rect.colliderect(player.rect):
                            break
                zombie_alive = True
                break
    
    for x in range(0,WORLD_X,128):
        for y in range(0, WORLD_Y,128):
        
            if (int(x/128)+int(y/128)) % 2 ==0:
                world.blit(terrain,(x,y),dark_grass)
            else:
                world.blit(terrain,(x,y),light_grass)

                         
    bow.x = player.rect.left
    bow.y = player.rect.y+105
    bow.rect.center = (bow.x,bow.y)
    
    for arrow_rect in generated_arrows:
        world.blit(arrow_pic, arrow_rect)
    player.draw(world)
    if zombie_alive:
        zombie.draw(world)
    
    if arrow_count == 0:
        bow.image = bow.empty_bow
    else:
        bow.image = bow.loaded_bow
        
    bow.draw(world)
    
    for arrow in arrows:
        arrow.draw(world)
           
    screen.blit(world, (-camera_x, -camera_y))
    
    arrow_text = arrow_font.render(str(arrow_count), True, (255,255,255))
    screen.blit(pygame.transform.scale(arrow_pic,(40,40)),(10,10))
    screen.blit(arrow_text, (55,10))
    
    for i in range(player.health):
        screen.blit(heart_pic,(10+i*45,55))
        
    kill_text=arrow_font.render(f"Kills: {kill_count}", True,(255,255,255))
    screen.blit(kill_text,(480,10))
    pygame.display.flip()

    clock.tick(60)  
if player.health <= 0:
    game_over_font = pygame.font.Font("ARMY RUST.ttf",80)
    game_over_text = game_over_font.render("GAME OVER",True,(180,0,0))
    game_over_rect = game_over_text.get_rect()
    game_over_rect.center =(320,320)
    
    exit_font = pygame.font.Font("ARMY RUST.ttf",30)
    exit_text = exit_font.render("Press ESC to Exit", True,(255,255,255))
    exit_rect = exit_text.get_rect()
    exit_rect.center = (320,380)
    
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit_game()
                
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
                
        screen.fill((125,95,49))
        screen.blit(game_over_text, game_over_rect)
        screen.blit(exit_text,exit_rect)
        
        pygame.display.flip()
        clock.tick(60)
pygame.quit()

                          
        
