import pygame 
import time 


pygame.init()

HEIGHT = 600
WIDTH = 600

WIDTH2 = 150
HEIGHT2 = 150

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Rocket Launcher")
img = pygame.image.load("/Users/javinkamalakkanann/Desktop/Pro Python Game Development /Rocket_Keys/images/space.png")
image = pygame.transform.scale(img, (WIDTH,HEIGHT))
hello = True
keys = [False,False,False,False]

while hello:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            hello = False
        if event.key == pygame.K_UP:
            keys[0] = True
        if event.key == pygame.K_DOWN:
            keys[1] = True
        if event.key == pygame.K_LEFT:
            keys[2] = True
        if event.key == pygame.K_RIGHT:
            keys[3] = True
    screen.blit(image, (0,0))
    time.sleep(2)
    player = pygame.image.load("/Users/javinkamalakkanann/Desktop/Pro Python Game Development /Rocket_Keys/images/rocket.png")
    playerp2 = pygame.transform.scale(player, (WIDTH2,HEIGHT2))
    screen.blit(playerp2, (0,0))
    pygame.display.update()
    if keys[0] == True:
        playerp2.y = playerp2.y - 10