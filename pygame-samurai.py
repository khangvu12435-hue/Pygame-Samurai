import pygame
import math
import random
screenWidth=1000
screenLength=500
screen = pygame.display.set_mode((screenWidth,screenLength))
run = True
round = True
Fg = 0
gametime = 0
roundNumber = 1
class character:
    def __init__(self,length,width,color,speed,jumpforce,x,y,energy):
        self.length = length
        self.width = width
        self.color = color
        self.speed = speed
        self.jumpforce = jumpforce
        self.x = x
        self.y = y
tomjump = 0.6
tomspeed = 0.5
tom = character(50,50,(100,100,100),tomspeed,tomjump,500,250,100)
enemy = character(10,10,(255,100,100),0.2,0,0,0,0)

#Get random number of enemiesd
numEnemies = random.randrange(10,20)

while run:
    print(roundNumber)
    #List of enemies
    enemies = []
    #Get Random position for each enemy & put in list
    for i in range(numEnemies):
        randomangle = random.random()*math.pi*2
        magnitudex = random.randrange(500,2000)
        magnitudey = random.randrange(250,2000)
        #Get Random Position
        enemy.x = magnitudex*(math.cos(randomangle))+screenWidth/2
        enemy.y = magnitudey*(math.sin(randomangle))+screenLength/2
        #Put this info in a list
        enemies.append({"x":enemy.x,"y":enemy.y,"length":enemy.length})
    round = True

    while round:
        gametime +=1
        #Gravity
        tom.y+=Fg
        Fg+=0.002

        #Draw Tom
        screen.fill((0,0,0))
        drawTom = pygame.draw.rect(screen,tom.color,(tom.x,tom.y,tom.length,tom.width))
        #Draw Ground
        ground = pygame.draw.rect(screen,(200,200,200),(0,400,1000,200))

        #No gravity if on ground
        if drawTom.colliderect(ground):
            Fg = 0
            tom.speed = tomspeed

        #Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_d]:
            tom.x+=tom.speed
            if Fg != 0 and tom.speed > 0:
                tom.speed -=0.0005
        if keys[pygame.K_a]:
            tom.x-=tom.speed
            if Fg != 0 and tom.speed > 0:
                tom.speed -=0.0005
        if keys[pygame.K_w] and Fg == 0:
            tom.y-=tom.jumpforce
        if Fg!=0:
            tom.y-=tom.jumpforce



        #Find Center of Player
        tomcenterx = tom.x+tom.width/2
        tomcentery = tom.y+tom.length/2

        #Mouse Position Relative to Tom
        mousex,mousey = pygame.mouse.get_pos()
        mousexRel,mouseyRel = mousex-tomcenterx,mousey-tomcentery
        if mousexRel == 0:
            mousexRel = 0.0000000001
        #Calculate End Position of Line
        r = 40
        slope = (mouseyRel)/(mousexRel)
        theta = math.atan(slope)
        endy = math.sin(theta)*100
        endx = math.cos(theta)*100


        #Draw Line
        if mousexRel < 0:
            endx*=-1
            endy*=-1
        line = pygame.draw.line(screen,(255,255,255),(endx/4+tomcenterx,endy/4+tomcentery),(endx+tomcenterx,endy+tomcentery),10)





        #Draw Enemy
        for i in (range(numEnemies)):
            #Get Angle
            distanceTomEnemyY = (enemies[i-1]["y"]-tomcentery)
            distanceTomEnemyX = (enemies[i-1]["x"] - tomcenterx)
            if distanceTomEnemyX == 0:
                distanceTomEnemyX = 0.000001
            TomEnemyAngle = math.atan(distanceTomEnemyY/distanceTomEnemyX)
            if distanceTomEnemyX < 0:
                TomEnemyAngle+=math.pi
            enemyup = math.sin(TomEnemyAngle)
            enemyside = math.cos(TomEnemyAngle)

            #Change Position
            if enemies[i-1]["y"]!=tom.y:
                enemies[i-1]["y"]-=0.2*enemyup
            if enemies[i-1]["x"]!=tom.x:
                enemies[i-1]["x"]-=0.2*enemyside

            drawEnemy = pygame.draw.circle(screen,enemy.color,(enemies[i-1]["x"],enemies[i-1]["y"]),enemies[i-1]["length"])
            if drawEnemy.colliderect(line):
                enemies[i-1]["length"]=0
            if drawEnemy.colliderect(drawTom):
                run = False
                round = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                round = False

        #update
        pygame.display.flip()
        n = 0
        for i in range(numEnemies):
            if enemies[i-1]["length"] == 0:
                n += 1
            if n == numEnemies:
                roundNumber+=1
                round = False
        
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
