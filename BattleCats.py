
import pygame
import os
import sys
import math
import json
from logic import UnitOperations, EnemyOperations
from visuals import Draw, DrawButtons, textplacement, DrawHealth, DrawBaseHealth
from menu import menuappear, ShiftInputLeft, ShiftInputRight,ApplyInput,mainmenuappear,levelselectappear,ApplyLevel,drawtextstart,settingsappear,pauseappear
from Unit import Unit
from Enemy import Enemy
from spawning import checkNextEnemy, spawnEnemies, resetTime
from death import updateSpirits


with open("CharacterDataSheet.json", "r") as file:
    data = json.load(file)

pygame.init()
pygame.mixer.init()

WIDTH,HEIGHT = 1250,750

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Battle Class")
clock = pygame.time.Clock()

#Colors
WHITE = (255,255,255)
BLACK = (0,0,0)
BLUE = (50,150,255)
GREEN = (50,200,50)
RED = (255,0,0)
PURPLE = (128,0,128)
ORANGE = (255, 165, 0)

#Variables
FrameRate = 60

UnitCount = 50
UnitBaseHealth = 5000
ShowHP = False
HPBarsToggle = pygame.Rect(310, 415, 130, 60)
UnitY = HEIGHT - 275
Units = []
for i in range(UnitCount):
    Units.append(Unit(data))

Cooldown = [999999999999999999] * 10
AssignedButtonTypes = [-1] * 10
ButtonError = [False] * 10
ErrorCooldown = [0] * 10
JewButtonError = False
JewErrorCooldown = 0

EnemyCount = 50
EnemyBaseHealth = 5000
EnemyY = HEIGHT - 275
Enemies = []
for i in range(EnemyCount):
    Enemies.append(Enemy(data))



Money = 0
BaseMoneySpeed = 170
MoneyLimit = 4500
JewButtonLevel = 1

NextAvailableUnit = 0
NextAvailableEnemy = 0
limitReached = False


Level = "Hell"


#sounds


#images
select = pygame.transform.scale(pygame.image.load('Background/selection.png').convert_alpha(), (WIDTH,HEIGHT))
menuscreen = pygame.transform.scale(pygame.image.load('Background/menu.png').convert_alpha(), (WIDTH,HEIGHT))
DogHouse = pygame.transform.scale(pygame.image.load('__Pngs__/doghouse.png').convert_alpha(), (HEIGHT/1.5, (HEIGHT/1.5)*(537/720)))



JewButtonSetup = pygame.transform.scale(pygame.image.load('__Pngs__/JewButton.png').convert_alpha(), (240, 240))
JewButton = JewButtonSetup.get_rect(topleft=(900+25,500+25))
StartButtonSetup = pygame.transform.scale(pygame.image.load('__Pngs__/Startbutton.png').convert_alpha(), (240, 240))
StartButton = StartButtonSetup.get_rect(topleft=(900+25,500+25))
LevelSelectSetup = pygame.transform.scale(pygame.image.load('__Pngs__/selectButton.png').convert_alpha(), (324, 116))
LevelSelect = LevelSelectSetup.get_rect(center=(WIDTH/2 - 250,600))
SettingsSetup = pygame.transform.scale(pygame.image.load('__Pngs__/selectButton.png').convert_alpha(), (324, 116))
Settings = SettingsSetup.get_rect(center=(WIDTH/2 + 250,600))
ResetSetup = pygame.transform.scale(pygame.image.load('__Pngs__/resetButton.png').convert_alpha(), (150, 50))
Reset = SettingsSetup.get_rect(topleft=(100,450))
backArrow = pygame.transform.scale(pygame.image.load('__Pngs__/backArrow.png').convert_alpha(), (80, 80))
VolSetup = pygame.transform.scale(pygame.image.load('__Pngs__/volume.png').convert_alpha(), (75, 60))
Vol = VolSetup.get_rect(topleft=(100,300))
GearSetup = pygame.transform.scale(pygame.image.load('__Pngs__/gear.png').convert_alpha(), (150,150))
Gear = GearSetup.get_rect(center=(WIDTH/2 + 150,500))
ExitSetup = pygame.transform.scale(pygame.image.load('__Pngs__/exit.png').convert_alpha(), (150*1.25,150))
Exit = ExitSetup.get_rect(center=(WIDTH/2 - 150,500))
PauseSetup = pygame.transform.scale(pygame.image.load('__Pngs__/pause.png').convert_alpha(), (50,50))
Pause = PauseSetup.get_rect(topleft=(15,15))

UnitButtonSetup = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/CatButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/TankButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/DivaButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/BombButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/TankmanButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/FishButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/RocketButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/TitanButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/PawnButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/TungButton.png').convert_alpha(), (150, 100)),
                   pygame.transform.scale(pygame.image.load('__Pngs__/BahaButton.png').convert_alpha(), (150, 100)),



                   pygame.transform.scale(pygame.image.load('__Pngs__/Emptybutton.png').convert_alpha(), (150, 100))]
UnitButton = [UnitButtonSetup[AssignedButtonTypes[0]].get_rect(topleft=(100, 500 + 25)),
              UnitButtonSetup[AssignedButtonTypes[1]].get_rect(topleft=(250, 500 + 25)),
              UnitButtonSetup[AssignedButtonTypes[2]].get_rect(topleft=(400, 500 + 25)),
              UnitButtonSetup[AssignedButtonTypes[3]].get_rect(topleft=(550, 500 + 25)),
              UnitButtonSetup[AssignedButtonTypes[4]].get_rect(topleft=(700, 500 + 25)),
              UnitButtonSetup[AssignedButtonTypes[5]].get_rect(topleft=(100, 600 + 25)),
              UnitButtonSetup[AssignedButtonTypes[6]].get_rect(topleft=(250, 600 + 25)),
              UnitButtonSetup[AssignedButtonTypes[7]].get_rect(topleft=(400, 600 + 25)),
              UnitButtonSetup[AssignedButtonTypes[8]].get_rect(topleft=(550, 600 + 25)),
              UnitButtonSetup[AssignedButtonTypes[9]].get_rect(topleft=(700, 600 + 25))
              ]

BackgroundPlaceholders = [
    pygame.transform.scale(pygame.image.load('Background/day.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/night.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/ruins.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/luza.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/incursion.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/hell.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/superhell.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/ultrahell.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/space.png').convert_alpha(), (150, 100)),
    pygame.transform.scale(pygame.image.load('Background/thirdimpact.png').convert_alpha(), (150, 100))
        
]
Backgrounds = [
    pygame.transform.scale(pygame.image.load('Background/day.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/night.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/ruins.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/luza.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/incursion.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/hell.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/superhell.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/ultrahell.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/space.png').convert_alpha(), (WIDTH,HEIGHT)),
    pygame.transform.scale(pygame.image.load('Background/thirdimpact.png').convert_alpha(), (WIDTH,HEIGHT))
        
]







def Button(position,numberclicked,unicode):
    global limitReached, JewButtonError, JewButtonLevel, JewButton, JewErrorCooldown, NextAvailableUnit, UnitButton, Cooldown, data, AssignedButtonTypes, FrameRate, Money, ButtonError, ErrorCooldown, MoneyLimit
    NextAvailableUnit = min(NextAvailableUnit, UnitCount)

    limitReached = True

    for i in range(UnitCount):
        if Units[i].UnitX == 0:
            NextAvailableUnit = i
            limitReached = False
            break

    for i in range(len(UnitButton)):
        if (AssignedButtonTypes[i] != -1 and not menu) and limitReached == False and ErrorCooldown[i] <= 0 and (UnitButton[i].collidepoint(position) or (numberclicked and (unicode -1 == i or unicode + 9 == i))) and Cooldown[i] >= data["Units"][AssignedButtonTypes[i]]["UnitCooldown"] * FrameRate and Units[NextAvailableUnit].UnitX == 0 and Money >= data["Units"][AssignedButtonTypes[i]]["UnitPrice"]:
            Units[NextAvailableUnit].UnitX = 1
            Units[NextAvailableUnit].UnitType = AssignedButtonTypes[i]
            Cooldown[i] = 0

            Money -= data["Units"][AssignedButtonTypes[i]]["UnitPrice"]
            Units[NextAvailableUnit].UnitHealth = data["Units"][AssignedButtonTypes[i]]["UnitHealth"]
            Units[NextAvailableUnit].UnitCooldown = 0
            Units[NextAvailableUnit].spawn()
            NextAvailableUnit += 1

            limitReached = True

            for j in range(NextAvailableUnit, UnitCount):
                if Units[j].UnitX == 0:
                    NextAvailableUnit = j
                    limitReached = False
                    break
        else:
            if (UnitButton[i].collidepoint(position) or (numberclicked and (unicode -1 == i or unicode + 9 == i))) and not menu:
                ButtonError[i] = True
                ErrorCooldown[i] = 0.15 * FrameRate
            
    if JewButton.collidepoint(position) and Money >= MoneyLimit - 1500 and JewButtonLevel < 8:
        Money -= MoneyLimit - 1500
        MoneyLimit += 1500
        JewButtonLevel += 1
    else:
        if JewButton.collidepoint(position):
            JewButtonError = True
            JewErrorCooldown = 0.15 * FrameRate
    





def Cooldowns():
    global Cooldown, Money, data, AssignedButtonTypes, ButtonError, FrameRate, JewButtonError, JewErrorCooldown
    if Money < MoneyLimit:
        Money += (BaseMoneySpeed*MoneyLimit)/(FrameRate*4500)
    else:
        Money = MoneyLimit
    for i in range(len(Cooldown)):
        Cooldown[i] += 1
        if ButtonError[i] == True:
            ErrorCooldown[i] -= 1
            if ErrorCooldown[i] <= 0:
                ButtonError[i] = False
    if JewButtonError == True:
        JewErrorCooldown -= 1
        if JewErrorCooldown <= 0:
            JewButtonError = False


def PlayMusic():
    global menu, Level, menuType, musicPlaying,volume
    pygame.mixer.music.set_volume(volume)
    if not menu and Level == "day" and not musicPlaying == "day":
        pygame.mixer.music.unload()
        pygame.mixer.music.load('__SFX__/day.mp3')
        pygame.mixer.music.play(-1)
        musicPlaying = "day"
    if not menu and Level == "night" and not musicPlaying == "night":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/night.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "night"
    if not menu and Level == "ruins" and not musicPlaying == "ruins":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/ruins.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "ruins"
    if not menu and Level == "luza" and not musicPlaying == "luza":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/luza.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "luza"
    if not menu and Level == "incursion" and not musicPlaying == "incursion":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/incursion.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "incursion"
    if not menu and Level == "hell" and not musicPlaying == "hell":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/hell.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "hell"
    if not menu and Level == "superhell" and not musicPlaying == "superhell":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/superhell.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "superhell"
    if not menu and Level == "ultrahell" and not musicPlaying == "ultrahell":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/ultrahell.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "ultrahell"
    if not menu and Level == "space" and not musicPlaying == "space":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/space.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "space"
    if not menu and Level == "thirdimpact" and not musicPlaying == "thirdimpact":
            pygame.mixer.music.unload()
            pygame.mixer.music.load('__SFX__/thirdimpact.mp3')
            pygame.mixer.music.play(-1)
            musicPlaying = "thirdimpact"
    if menu and menuType == "Main" and not musicPlaying == "Main":
        pygame.mixer.music.unload()
        pygame.mixer.music.load('__SFX__/main.mp3')
        pygame.mixer.music.play(-1)
        musicPlaying = "Main"
    if menu and menuType == "Select" and not musicPlaying == "Select":
        pygame.mixer.music.unload()
        pygame.mixer.music.load('__SFX__/unitselect.mp3')
        pygame.mixer.music.play(-1)
        musicPlaying = "Select"
    if menu and menuType == "LevelSelect" and not musicPlaying == "LevelSelect":
        pygame.mixer.music.unload()
        pygame.mixer.music.load('__SFX__/levelselect.mp3')
        pygame.mixer.music.play(-1)
        musicPlaying = "LevelSelect"
    if menu and menuType == "Settings" and not musicPlaying == "Settings":
        pygame.mixer.music.unload()
        pygame.mixer.music.load('__SFX__/unitselect.mp3')
        pygame.mixer.music.play(-1)
        musicPlaying = "Settings"

    

def StatReset():
    global Cooldown, ButtonError, ErrorCooldown, Money, BaseMoneySpeed, MoneyLimit, JewButtonLevel, NextAvailableUnit, NextAvailableEnemy, UnitBaseHealth, EnemyBaseHealth
    resetTime()
    EnemyBaseHealth = 5000
    UnitBaseHealth = 5000
    for i in range(UnitCount):
        Units[i].UnitX = 0
        Units[i].UnitHealth = 0
        Units[i].UnitType = 0
        Units[i].UnitAnimation = 0
        Units[i].UnitAtkAnimation = 0
        Units[i].UnitCooldown = 0
    Cooldown = [999999999999999999] * 10
    ButtonError = [False] * 10
    ErrorCooldown = [0] * 10

    for i in range(EnemyCount):
        Enemies[i].EnemyX = WIDTH
        Enemies[i].EnemyCooldown = 0
        Enemies[i].EnemyHealth = 0
        Enemies[i].EnemyType = 0
        Enemies[i].EnemyAnimation = 0
        Enemies[i].EnemyAtkAnimation = 0

    Money = 0
    BaseMoneySpeed = 170
    MoneyLimit = 4500
    JewButtonLevel = 1

    NextAvailableUnit = 0
    NextAvailableEnemy = 0

def sortUnitCost():
    global data, sortedIndeces

    sortedIndeces = [0]

    for currentIndex in range(1, len(data["Units"])):
        
        currentPrice = data["Units"][currentIndex]["UnitPrice"]

        j = len(sortedIndeces) - 1

        while j >= 0 and data["Units"][sortedIndeces[j]]["UnitPrice"] > currentPrice:
            j -= 1

        sortedIndeces.insert(j + 1, currentIndex)

def alreadySelected(potentialUnit):
    for i in range(10):
        if AssignedButtonTypes[i] == potentialUnit:
            return True
    return False

StatReset()
menu = True
menuType = "Main"
running = True
musicPlaying = "N/A"
volume = 1
PlayMusic()
nextAvailableButton = 0
input_index = 1
level_index = 0
leftArrow = pygame.Rect((WIDTH/2)-400,300,150,200)
rightArrow = pygame.Rect((WIDTH/2)+250,300,150,200)
leftArrow2 = pygame.Rect((WIDTH/2)-400,200,150,200)
rightArrow2 = pygame.Rect((WIDTH/2)+250,200,150,200)
backgroundshift = [5,5,-20,-140,-75,-30,-90,-15,-15,-100]
volsquare = 10
voldown = pygame.Rect(250,300,60,60)
volup = pygame.Rect(820,300,60,60)
volsquares = [(320,300,40,60),(370,300,40,60),(420,300,40,60),(470,300,40,60),(520,300,40,60),(570,300,40,60),(620,300,40,60),(670,300,40,60),(720,300,40,60),(770,300,40,60)]
SettingsBack = pygame.Rect(1100,600,100,100)
sortedIndeces = [0] * len(data)
sortUnitCost()
paused = False
frozen = None

while running:
    displayUnit = pygame.transform.scale(UnitButtonSetup[sortedIndeces[input_index]],(300,200))
    displayButton = displayUnit.get_rect(topleft=((WIDTH/2)-150,200))
    displayBackground = pygame.transform.scale(BackgroundPlaceholders[level_index],(300,200))
    displayBGButton = displayBackground.get_rect(topleft=((WIDTH/2)-150,300))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONUP:
            if menu and menuType == "Select":
                if StartButton.collidepoint(event.pos):
                    menu = False
                    StatReset()
                    pygame.mixer.music.unpause()
                if Reset.collidepoint(event.pos):
                    AssignedButtonTypes = [-1] * 10
                    nextAvailableButton = 0
                if leftArrow2.collidepoint(event.pos):
                    if input_index > 1:
                        input_index -= 1
                if rightArrow2.collidepoint(event.pos):
                    if input_index < len(data["Units"])-1:
                        input_index += 1
                if displayButton.collidepoint(event.pos) and not alreadySelected(sortedIndeces[input_index]):
                    nextAvailableButton = ApplyInput(nextAvailableButton,AssignedButtonTypes,sortedIndeces[input_index])
            if menu and menuType == "Main":
                if LevelSelect.collidepoint(event.pos):
                    menuType = "LevelSelect"
                    Level = "N/A"
                if Settings.collidepoint(event.pos):
                    menuType = "Settings"
            
            if menu and menuType == "LevelSelect":
                if leftArrow.collidepoint(event.pos):
                    if level_index > 0:
                        level_index -= 1
                if rightArrow.collidepoint(event.pos):
                    if level_index < len(BackgroundPlaceholders) - 1:
                        level_index += 1
                if displayBGButton.collidepoint(event.pos):
                    Level = ApplyLevel(Level,level_index)
                    menuType = "Select"
            if menu and menuType == "Settings":
                if HPBarsToggle.collidepoint(event.pos):
                    ShowHP = not ShowHP
                if Vol.collidepoint(event.pos):
                    if volume > 0:
                        volume = 0
                    else:
                        volume = volsquare / 10
                if voldown.collidepoint(event.pos):
                    if volsquare > 0:
                        volsquare -= 1
                        volume = volsquare/10
                if volup.collidepoint(event.pos):
                    if volsquare < 10:
                        volsquare += 1
                        volume = volsquare/10
                for i in range(len(volsquares)):
                    temp = pygame.Rect(volsquares[i])
                    if temp.collidepoint(event.pos):
                        volsquare = i + 1
                        volume = volsquare/10
                if SettingsBack.collidepoint(event.pos) and not paused:
                    menuType = "Main"
                if SettingsBack.collidepoint(event.pos) and paused:
                    menuType = "Select"
                    menu = False
                    pygame.mixer.music.pause()
       
            else:
                Button(event.pos,False,-1000)
            
            if not menu and paused:
                if Gear.collidepoint(event.pos):
                    menuType = "Settings"
                    menu = True
                    pygame.mixer.music.unpause()
                if Exit.collidepoint(event.pos):
                    StatReset()
                    menu = True
                    menuType = "Main"
                    running = True
                    musicPlaying = "N/A"
                    volume = 1
                    PlayMusic()
                    nextAvailableButton = 0
                    input_index = 1
                    level_index = 0
                    paused = False
                    frozen = None
                    AssignedButtonTypes = [-1] * 10
            if not menu:
                if Pause.collidepoint(event.pos):
                    paused = not paused
                    frozen = screen.copy()
             

        if event.type == pygame.KEYDOWN:
            if not menu and event.unicode.isdigit():
                Button((-100,-100),True,int(event.unicode))
            if event.key == pygame.K_LEFT and menu and menuType == "Select":
                if input_index > 1:
                    input_index -= 1
                print("shift left")
            if event.key == pygame.K_RIGHT and menu and menuType == "Select":
                if input_index < len(data["Units"])-1:
                    input_index += 1
                print(input_index)
            if event.key == pygame.K_SPACE and menu and menuType == "Select" and not alreadySelected(sortedIndeces[input_index]):
                nextAvailableButton = ApplyInput(nextAvailableButton,AssignedButtonTypes,sortedIndeces[input_index])
            
            
            if event.key == pygame.K_LEFT and menu and menuType == "LevelSelect":
                if level_index > 0:
                    level_index -= 1
                
            if event.key == pygame.K_RIGHT and menu and menuType == "LevelSelect":
                if level_index < len(BackgroundPlaceholders) - 1:
                    level_index += 1
            if event.key == pygame.K_SPACE and menu and menuType == "LevelSelect":
                Level = ApplyLevel(Level,level_index)
                menuType = "Select" 
            if event.key == pygame.K_ESCAPE and not menu:
                paused = not paused
                frozen = screen.copy()       
                
        


    if not menu and not paused:
        PlayMusic()
        pygame.mixer.music.unpause()
        Draw(screen,data,Units,Enemies,UnitY,EnemyY,UnitCount,EnemyCount,DogHouse,Backgrounds[level_index],backgroundshift[level_index],PauseSetup)
        DrawHealth(UnitCount,Units,screen,Enemies,data,EnemyY,EnemyCount,UnitY,ShowHP)
        DrawBaseHealth(screen, UnitBaseHealth, EnemyBaseHealth,ShowHP)
        updateSpirits(screen)
        EnemyBaseHealth = UnitOperations(UnitCount,Units,data,FrameRate,EnemyCount,Enemies,EnemyBaseHealth,screen,UnitY)
        Money, UnitBaseHealth = EnemyOperations(EnemyCount,Enemies,data,FrameRate,UnitCount,Units,UnitBaseHealth,Money,screen,EnemyY)
        DrawButtons(screen,UnitButton,UnitButtonSetup,ButtonError,Cooldown,data,FrameRate,AssignedButtonTypes,JewButtonError,JewButtonSetup,True,StartButtonSetup)
        Cooldowns()
        textplacement(screen,data,Money,MoneyLimit,JewButtonLevel)
        NextAvailableEnemy = checkNextEnemy(Enemies)
        spawnEnemies(screen,FrameRate,Level,Enemies,data,NextAvailableEnemy)
        if limitReached == True:
                warningFont = pygame.font.SysFont("arial", 25, bold=True)
                warning = warningFont.render("Unit Limit Reached!", True, RED)
                screen.blit(warning, warning.get_rect(center=(WIDTH/2, 200)))
    elif paused and not menu:
        screen.blit(frozen,(0,0))
        pauseappear(screen,GearSetup,ExitSetup,PauseSetup)
        pygame.mixer.music.pause()

    elif menu and menuType == "Select":
        PlayMusic()

        menuappear(AssignedButtonTypes,data,screen,select,UnitButtonSetup,input_index,displayUnit,ResetSetup)

        DrawButtons(screen,UnitButton,UnitButtonSetup,ButtonError,Cooldown,data,FrameRate,AssignedButtonTypes,JewButtonError,JewButtonSetup,False,StartButtonSetup)
        drawtextstart(screen)
    elif menu and menuType == "Main":
        PlayMusic()
        mainmenuappear(screen,menuscreen,LevelSelectSetup,SettingsSetup)

    elif menu and menuType == "LevelSelect":
        PlayMusic()
        levelselectappear(screen,displayBackground,select,level_index)

    elif menu and menuType == "Settings":
        PlayMusic()
        settingsappear(screen,volume,select,VolSetup,volsquare,volsquares,backArrow,ShowHP)


    keys = pygame.key.get_pressed()
    pygame.display.flip()
    clock.tick(FrameRate)

pygame.quit()
pygame.mixer.quit()
sys.exit()
