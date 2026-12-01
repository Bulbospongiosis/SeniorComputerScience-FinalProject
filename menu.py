import pygame
import os
import json

pygame.font.init()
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



def mainmenuappear(screen,menuscreen,LevelSelectSetup,SettingsSetup):
    screen.blit(menuscreen, (0, 0))
    title = TITLE_FONT2.render("BATTLE KATS", True, BLACK)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 300)))
    screen.blit(LevelSelectSetup, (WIDTH/2 - 324/2 - 250, 600-116/2))
    screen.blit(SettingsSetup, (WIDTH/2 - 324/2 + 250, 600-116/2))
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