import pygame

if not pygame.get_init():
    pygame.init()
WIDTH,HEIGHT = 1250,750
s = pygame.display.set_mode((WIDTH,HEIGHT))

SpiritX = [-100] * 1000
SpiritY = [5000] * 1000
SpiritFrames = [pygame.transform.scale(pygame.image.load('__Pngs__/soul0.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul0.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul1.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul1.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul2.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul2.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul3.png').convert_alpha(),(58,58)),
                pygame.transform.scale(pygame.image.load('__Pngs__/soul3.png').convert_alpha(),(58,58))]
SpiritFrame = [0] * 1000

def nextSpirit():
    for i in range(len(SpiritY)):
        if SpiritY[i] > 4000:
            return i
def Unitdie(Units,i,UnitY):
    spirit = nextSpirit()
    SpiritX[spirit] = Units[i].UnitX
    SpiritY[spirit] = -60 + UnitY
def Enemydie(Enemies,i,EnemyY):
    spirit = nextSpirit()
    SpiritX[spirit] = Enemies[i].EnemyX
    SpiritY[spirit] = -60 + EnemyY
def updateSpirits(screen):
    for i in range(len(SpiritY)):
        if SpiritFrame[i] < 7:
            SpiritFrame[i] += 1
        else:
            SpiritFrame[i] = 0
        if SpiritY[i] < 0:
            SpiritY[i] = 5000
        if SpiritY[i] < 3000:
            SpiritY[i] -= 3
            screen.blit(SpiritFrames[SpiritFrame[i]],(SpiritX[i],SpiritY[i]))
        
        