import pygame
import os
import json

pygame.font.init()
pygame.init()
WIDTH,HEIGHT = 1250,750

WHITE = (255,255,255)
BLUE = (50,150,255)
BLACK = (0,0,0)
BLACKISH = (35,0,20)

TITLE_FONT = pygame.font.Font("Fonts/ScratchKidsRegular-2vn5w.ttf", 175)
TITLE_FONT2 = pygame.font.Font("Fonts/ScratchKidsRegular-2vn5w.ttf", 200)
HEADING_FONT = pygame.font.Font("Fonts/MinecraftTen-VGORe.ttf", 35)
START_FONT = pygame.font.Font("Fonts/MinecraftTen-VGORe.ttf", 50)
mini_font = pygame.font.Font("Fonts/MinecraftTen-VGORe.ttf", 20)


def pauseappear(screen,Gear,Exit,Pause):
    shape_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(shape_surf, (0, 0, 0, 128), shape_surf.get_rect())
    screen.blit(shape_surf, (0, 0))
    title = TITLE_FONT2.render("PAUSED", True, BLACK)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 300)))
    screen.blit(Gear,Gear.get_rect(center=(WIDTH/2 + 150,500)))
    screen.blit(Exit,Exit.get_rect(center=(WIDTH/2 - 150,500)))
    screen.blit(Pause,Pause.get_rect(topleft=(15,15)))

def settingsappear(screen,volume,bg,volsetup,volsquare,volsquares,backArrow,ShowHP):
    screen.blit(bg,(0,0))
    title = TITLE_FONT2.render("BATTLE KATS SETTINGS", True, BLACK)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 100)))
    vol = HEADING_FONT.render("Volume", True, BLACK)
    screen.blit(vol, vol.get_rect(center=(210, 250)))
    screen.blit(volsetup,(150,300))

    # Friendly HP Bar Toggle
    hp_title = HEADING_FONT.render("HP Bars", True, BLACK)
    screen.blit(hp_title, hp_title.get_rect(center=(205, 445)))

    toggle_rect = pygame.Rect(310, 415, 130, 60)

    pygame.draw.rect(screen, BLACK, toggle_rect)

    pygame.draw.rect(
        screen,
        (30, 220, 30) if ShowHP else (200, 50, 50),
        toggle_rect.inflate(-5, -5)
    )

    toggle_text = START_FONT.render(
        "ON" if ShowHP else "OFF",
        True,
        BLACK
    )

    screen.blit(toggle_text, toggle_text.get_rect(center=toggle_rect.center))

    pygame.draw.rect(screen,(200,200,200),(250,300,60,60))
    pygame.draw.rect(screen,(200,200,200),(820,300,60,60))

    pygame.draw.rect(screen,(150,150,150) if volsquare < 1 or volume == 0 else (30,255,30),volsquares[0])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 2 or volume == 0 else (30,255,30),volsquares[1])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 3 or volume == 0 else (30,255,30),volsquares[2])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 4 or volume == 0 else (30,255,30),volsquares[3])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 5 or volume == 0 else (30,255,30),volsquares[4])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 6 or volume == 0 else (30,255,30),volsquares[5])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 7 or volume == 0 else (30,255,30),volsquares[6])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 8 or volume == 0 else (30,255,30),volsquares[7])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 9 or volume == 0 else (30,255,30),volsquares[8])
    pygame.draw.rect(screen,(150,150,150) if volsquare < 10 or volume == 0 else (30,255,30),volsquares[9])

    plus = START_FONT.render("+", True, BLACK)
    screen.blit(plus, plus.get_rect(center=(850, 335)))
    min = START_FONT.render("-", True, BLACK)
    screen.blit(min, min.get_rect(center=(280, 335)))

    pygame.draw.rect(screen,BLACK,(1095,595,110,110))
    pygame.draw.rect(screen,(150,150,150),(1100,600,100,100))
    screen.blit(backArrow,backArrow.get_rect(center=(1150,650)))

    if volume == 0:
        pygame.draw.line(screen,(255,0,0),(150,300),(225,360),6)
        pygame.draw.line(screen,(255,0,0),(225,300),(150,360),6)

def mainmenuappear(screen,menuscreen,LevelSelectSetup,SettingsSetup):
    screen.blit(menuscreen, (0, 0))
    title = TITLE_FONT2.render("BATTLE KATS", True, BLACK)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 300)))
    screen.blit(LevelSelectSetup, (WIDTH/2 - 324/2 - 250, 600-116/2))
    screen.blit(SettingsSetup, (WIDTH/2 - 324/2 + 250, 600-116/2))
    start = HEADING_FONT.render("PLAY", True, BLACK)
    screen.blit(start, start.get_rect(center=(WIDTH/2 - 250, 605)))
    setting = HEADING_FONT.render("SETTINGS", True, BLACK)
    screen.blit(setting, setting.get_rect(center=(WIDTH/2 + 250, 605)))
def levelselectappear(screen,image,background,level_index):
    screen.blit(background, (0, 0))
    screen.blit(image, ((WIDTH/2)-150,300))
    title = TITLE_FONT.render("BATTLE KATS", True, BLACK)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 105)))
    help = HEADING_FONT.render("Level Select", True, BLACK)
    screen.blit(help, help.get_rect(center=(WIDTH // 2, 250)))
    instructions = HEADING_FONT.render("Press arrow keys to switch levels, press space to select", True, BLACK)
    screen.blit(instructions, instructions.get_rect(center=(WIDTH // 2, 620)))
    pygame.draw.polygon(screen,BLACK,(((WIDTH/2)-250,300),((WIDTH/2)-250,500),((WIDTH/2)-400,400)))
    pygame.draw.polygon(screen,BLACK,(((WIDTH/2)+250,300),((WIDTH/2)+250,500),((WIDTH/2)+400,400)))
    levels = ["day","night","ruins","luza","incursion","hell","superhell","ultrahell","space","thirdimpact"]
    levelNameColor = [BLACK,WHITE,BLACK,BLACK,WHITE,(100,0,0),(50,0,0),(30,0,0),WHITE,WHITE,WHITE]
    levelName = HEADING_FONT.render(levels[level_index], True, levelNameColor[level_index])
    screen.blit(levelName, levelName.get_rect(center=(WIDTH // 2, 400)))
    
def ApplyLevel(Level,level_index):
    levels = ["day","night","ruins","luza","incursion","hell","superhell","ultrahell","space","thirdimpact"]
    return levels[level_index]
def menuappear(AssignedButtonTypes,data,screen,background,UnitButtonSetup,input_index,displayUnit,reset):
    # Draw original background
    screen.blit(background, (0, 0))

    WIDTH, HEIGHT = screen.get_size()

    # Game title
    title = TITLE_FONT.render("BATTLE KATS", True, BLACK)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 105)))

    # Title underline
    #pygame.draw.line(screen, BLUE, (400, 110), (850, 110), 3)

    # Character selection heading
    heading = HEADING_FONT.render("CHOOSE YOUR TEAM", True, BLACK)
    screen.blit(heading, heading.get_rect(center=(480, 480)))

    # Character selection border
    pygame.draw.rect(screen, BLACKISH, (85, 510, 780, 232), 2)

    screen.blit(displayUnit, ((WIDTH/2)-150,200))
    screen.blit(reset, (100,450))
    
    minitext = mini_font.render("Reset Team", True, BLACK)
    screen.blit(minitext, minitext.get_rect(topleft=(117, 467)))

    

    pygame.draw.polygon(screen,BLACK,(((WIDTH/2)-250,200),((WIDTH/2)-250,400),((WIDTH/2)-400,300)))
    pygame.draw.polygon(screen,BLACK,(((WIDTH/2)+250,200),((WIDTH/2)+250,400),((WIDTH/2)+400,300)))

def drawtextstart(screen):
    start = START_FONT.render("START", True, BLACK)
    screen.blit(start, start.get_rect(center=(1045, 625)))
def ShiftInputLeft(input_index):
    
    return input_index

def ShiftInputRight(input_index):
    if input_index > 0:
        input_index += 1
    return input_index

def ApplyInput(next,AssignedButtonTypes,input_index):
    if next < 10:
        AssignedButtonTypes[next] = input_index
        next += 1
    return next