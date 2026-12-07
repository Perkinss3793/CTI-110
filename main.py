# Terminal -> New Terminal
# python -m pip install pygame-ce    <----Type and install on computer at home to run game. ; Type it into your new terminal and install. ; Close the program after you import pygame and re-open to get rid of yellow squiggly
# Create a main.py file to store code

import pygame
import random

# Create a pygame object
pygame.init()

clock = pygame.time.Clock()

Grendel_timer = 0

# Create the dimensions for the background(game screen). ; Change when needed ; Save as a .png
width = 1000
height = 800



# Create a screen for the game
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("The Honorable King Arthur & The Honorable Joan of Arc Adventures")

# Import and resize the King Arthur's image
player = pygame.image.load("KingArthur.png").convert_alpha()
player = pygame.transform.scale(player, (150,150))

# Import and resize Joan of Arc's image
player1 = pygame.image.load("JoanofArc.png").convert_alpha()
player1 = pygame.transform.scale(player1, (150,150))

# Make the dragon the adversary (Grendel)

Grendel = pygame.image.load("Grendel.jpg").convert_alpha()
Grendel = pygame.transform.scale(Grendel, (150,150))




# Set the player in the middle (0,0)
player_x = 0
player_y = 0

player1_x = 1
player1_y = 1

# Create dragon rectangle
Grendel_rect = Grendel.get_rect()
  
# Game loop - keeps the game running unless you click the "X" in the top corner to quit.
running = True
while running == True:
    for event in pygame.event.get():
        if event.type ++ pygame.QUIT:
            running = False
            
    # Get the key input from the user
    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_LEFT]:
        player_x -= 5
    if keys[pygame.K_RIGHT]:
        player_x += 5
            
    # Y axis is opposite of normal
    if keys[pygame.K_UP]:
        player_y -=5
        
    if keys[pygame.K_DOWN]:
        player_y +=5
        
    # Draw the background
    screen.blit(background, (0,0))
    
    # Represent the player as a rectangle
    player_rect = player.get_rect()
    player_rect.x = player_x
    player_rect.y = player_y
    
    # Represent dragon as a rectangle
    Grendel_timer += clock.get_time()
    
    
    
    if Grendel_timer > 2000:
        Grendel_rect.x = random.randint(5, width/2)
        Grendel_rect.y = random.randint(5, height/2)
        Grendel_timer = 0
    
    # Draw the player object on the screen
    screen.blit(player, player_rect)
    screen.blit(Grendel, Grendel_rect)
    
    pygame.display.update()
    clock.tick(60)
    
pygame.quit()