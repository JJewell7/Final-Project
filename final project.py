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

#World & Screen Sizes
clock = pygame.time.Clock()
SCREEN_X = 640
SCREEN_Y = 640
WORLD_X = 1280
WORLD_Y = 1280

#World is bigger than screen
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y))
world = pygame.Surface((WORLD_X, WORLD_Y))


pygame.display.set_caption("Archer Apocalypse")

#Intro Screen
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

#Game Intro - Player & Zombies Starting Positions
running = True
player = Player(200,300)
zombie = Zombie(400,300)
zombie_alive = True

#Generate bow on player arm
bow =Bow((player.rect.left,player.rect.y+105))

#Managing group for arrows fired
arrows=pygame.sprite.Group()

#Initial coints Sound effects
arrow_count = 10
arrow_sound = pygame.mixer.Sound("arrow_sound.mp3")
zombie_death = pygame.mixer.Sound("zombie_death.mp3")
death_sound = pygame.mixer.Sound("death_sound.mp3")
kill_count = 0

#Size on generated arrows on map
arrow_pic = pygame.image.load("arrow.png").convert_alpha()
arrow_pic=pygame.transform.scale(arrow_pic,(64,64))

#Managing group for generated arrows
generated_arrows = []

#Randomly spawn 5 arrows 
for i in range(5):
    arrow_x = random.randint(0,WORLD_X - 64)
    arrow_y = random.randint(0,WORLD_Y -64)
    
    arrow_rect = pygame.Rect(arrow_x,arrow_y, 64,64)
    generated_arrows.append(arrow_rect)

#Arrow Count Font
arrow_font = pygame.font.Font("ARMY RUST.ttf", 30)

#Load Health Hearts on Screen
heart_pic = pygame.image.load("heart.png")
heart_pic.set_colorkey((255,0,255))
heart_pic = pygame.transform.scale(heart_pic,(40,40))

#Damage cooldown for zombie
zombie_hit = -1000
zombie_cooldown = 1000

#Grass Grid 
terrain = pygame.image.load("spritesheet_tiles.png").convert_alpha()
dark_grass = (640,128,128,128)
light_grass = (768,128,128,128)


#Initalizes camera starting position at 0,0 in the world
camera_x = 0
camera_y=0

#Looped Background Music
pygame.mixer.music.load("background_music.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quit_game()
        
        #Input to player for WASD movement - Calculate arrow direction based on mouse click   
        player.handle_event(event)
        bow.handle_event(event, camera_x,camera_y)
       
       
        #If we have arrows shoot and arrow
        if event.type == pygame.MOUSEBUTTONDOWN:
            if arrow_count >0:
                
                #Arrow in front of bow
                arrow_x = bow.x + (bow.vx/ARROW_SPEED) *64
                arrow_y = bow.y +(bow.vy/ARROW_SPEED) *64
                arrow = Arrow((arrow_x,arrow_y),bow.vx,bow.vy)
                arrows.add(arrow)
                
                #Sound effect played when arrow is shot - arrow count goes down
                arrow_count -=1
                arrow_sound.play()
            
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running=False
            
    #Updating position of arrows fired and player movement        
    arrows.update(WORLD_X,WORLD_Y)
    player.update(WORLD_X, WORLD_Y)
    
    #Collect arrow if players Rect touches generated arrows rect
    for arrow_rect in generated_arrows[:]:
        if player.rect.colliderect(arrow_rect):
            arrow_count +=1
            generated_arrows.remove(arrow_rect)
        
        #Respawns arrows away from player when player collects arrow
            while True:
                arrow_x = random.randint(0,WORLD_X-64)
                arrow_y = random.randint(0,WORLD_Y -64)
            
                new_arrow = pygame.Rect(arrow_x, arrow_y, 64,64)
            
                if not new_arrow.colliderect(player.rect):
                    generated_arrows.append(new_arrow)
                    break
    #Used to determine where the part of the world that is shown starts
    # Taking the x and y coordinates of the center of the player relative to the world
    #Subtracts 320 from that to keep player in the center.
    #Camera x and y values are the coordinates of the top-left corner of the 640x640 screen
    #In terms of the 1280 x 1280 world
    camera_x = player.rect.centerx - int(SCREEN_X /2)
    camera_y = player.rect.centery -int(SCREEN_Y /2)
    
    #Keeps camera in world boundaries
    if camera_x <0:
        camera_x = 0
    
    if camera_y <0:
        camera_y = 0
    
    if camera_x > WORLD_X - SCREEN_X:
        camera_x = WORLD_X - SCREEN_X
        
    if camera_y > WORLD_Y - SCREEN_Y:
        camera_y = WORLD_Y - SCREEN_Y

    #Moves Zombie toward player
    if zombie_alive:
        zombie.update(player)
       
        #Gets how long the game has been running 
        if player.rect.colliderect(zombie.rect):
            game_time = pygame.time.get_ticks()
            
            #Calculates time since last zombie hit if true drops player health
            if game_time- zombie_hit>= zombie_cooldown:
                player.health -=1
                
                #Allows loop to continue running using the 1 second cooldown math
                zombie_hit = game_time
    
    #Ends game when player health 0           
    if player.health <= 0:
        running = False
    #If arrow hits zombie remove arrow - lower zombie health
    if zombie_alive:  
        for arrow in arrows:
            if arrow.rect.colliderect(zombie.rect):
                zombie.health -= 1
                arrow.kill()
                #When a zombie is killed add to kill count
                if zombie.health <= 0:
                    zombie_alive = False
                    kill_count +=1
                    zombie_death.play()
                #When a zombie is killed spawn another one randomly away from player
                    while True:
                        zombie_x=random.randint(0,WORLD_X -93)
                        zombie_y = random.randint(0,WORLD_Y - 161)
                    
                        zombie = Zombie(zombie_x,zombie_y)
                    
                        if not zombie.rect.colliderect(player.rect):
                            break
                zombie_alive = True
                break
    #Alternating grass tile world
    for x in range(0,WORLD_X,128):
        for y in range(0, WORLD_Y,128):
        
            if (int(x/128)+int(y/128)) % 2 ==0:
                world.blit(terrain,(x,y),dark_grass)
            else:
                world.blit(terrain,(x,y),light_grass)

     #Bow glued to player                    
    bow.x = player.rect.left
    bow.y = player.rect.y+105
    bow.rect.center = (bow.x,bow.y)
    
    #Displays player zombies arrows
    for arrow_rect in generated_arrows:
        world.blit(arrow_pic, arrow_rect)
    player.draw(world)
    if zombie_alive:
        zombie.draw(world)
    #Changesto Empty Bow if no arrows
    if arrow_count == 0:
        bow.image = bow.empty_bow
    else:
        bow.image = bow.loaded_bow
    
    #Draw bow and fired arrows
    bow.draw(world)
    
    for arrow in arrows:
        arrow.draw(world)
    
    #Blits the 1280x1280 world onto the 640x640 screen, but only displaying the part of the world
    # calculated by the camera coordinates centering our player
    #The theres a minus sign because in order for the camera/player to move right
    #The displayed world would have to shift left so that the player stays in center of screen
    screen.blit(world, (-camera_x, -camera_y))
    
    # Display arrow count
    arrow_text = arrow_font.render(str(arrow_count), True, (255,255,255))
    screen.blit(pygame.transform.scale(arrow_pic,(40,40)),(10,10))
    screen.blit(arrow_text, (55,10))
    
    #Display hearts on screen
    for i in range(player.health):
        screen.blit(heart_pic,(10+i*45,55))
    
    #Display Kill count
    kill_text=arrow_font.render(f"Kills: {kill_count}", True,(255,255,255))
    screen.blit(kill_text,(480,10))
    pygame.display.flip()

    clock.tick(60)  
if player.health <= 0:
    death_sound.play()
    #Game Over Screen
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

                          
        

