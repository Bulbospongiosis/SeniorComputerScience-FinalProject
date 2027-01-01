import pygame
WIDTH,HEIGHT = 1250,750

Frame = 0
Second = 0

def resetTime():
    global Frame, Second
    Frame = 0
    Second = 0

def spawnEnemies(screen,FrameRate,Level,Enemies,data,next):
    global Frame, Second
    
    if Frame == 0:
        match Level:
            #Level Day
            case "day":
                match Second%30:
                    case 1|2|4|7|8|9|12|15|16|21|25|27:
                        spawn(0,Enemies,data,next)
                    case 4|10|12|15|16|21|25:
                        spawn(1,Enemies,data,next)
                    case 5|12|15|17|24|29:
                        spawn(2,Enemies,data,next)
            case "night":
                match Second%30:
                    case 1|2|4|7|8|9|12|15|16|21|25|27:
                        spawn(0,Enemies,data,next)
                    case 4|10|12|15|16|21|25|27|29:
                        spawn(3,Enemies,data,next)
                    case 3|5|8|12|17|20|24|29:
                        spawn(4,Enemies,data,next)
            case "ruins":
                match Second%30:
                    case 1|16:
                        spawn(5,Enemies,data,next)
                    case 1|2|4|7|8|9|12|15|16|21|25|27:
                        spawn(0,Enemies,data,next)
                    case 2|4|10|12|15|16|21|25|27|29:
                        spawn(2,Enemies,data,next)
            case "luza":
                match Second:
                    case 0:
                        spawn(7,Enemies,data,next)
            case "incursion":
                match Second:
                    case 5:
                        spawn(6,Enemies,data,next)
                match Second%45:
                    case 1|2|3:
                        spawn(4,Enemies,data,next)
            case "thirdimpact":
                match Second:
                    case 0:
                        spawn(8,Enemies,data,next)
    
    
    Frame += 1
    if Frame >= FrameRate:
        Frame = 0
        Second += 1
                    
                    
                    
def spawn(type,Enemies,data,n):
    next = checkNextEnemy(Enemies)
    Enemies[next].EnemyX = WIDTH - 10
    Enemies[next].EnemyType = type
    Enemies[next].EnemyHealth = data["Enemy"][Enemies[next].EnemyType]["EnemyHealth"]
    Enemies[next].spawn()
def checkNextEnemy(Enemies):
    for i in range(len(Enemies)):
        if Enemies[i].EnemyX > WIDTH - 10:
            return i


    