import pygame
WIDTH,HEIGHT = 1250,750

Frame = 0
Second = 0

def spawnEnemies(screen,FrameRate,Level,Enemies,data,next):
    global Frame, Second
    Frame += 1
    if Frame >= FrameRate:
        Frame = 0
        Second += 1
    if Frame == 0:
        match Level:
            #Level Day
            case "day":
                match Second:
                    case 2:
                        spawn(0,Enemies,data,next)
                    case 5:
                        spawn(1,Enemies,data,next)
def spawn(type,Enemies,data,next):
    Enemies[next].EnemyX = WIDTH - 10
    Enemies[next].EnemyType = type
    Enemies[next].EnemyHealth = data["Enemy"][Enemies[next].EnemyType]["EnemyHealth"]
def checkNextEnemy(Enemies):
    for i in range(len(Enemies)):
        if Enemies[i].EnemyX > WIDTH - 10:
            return i


    