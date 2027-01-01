
import pygame

#Colors
WHITE = (255,255,255)
BLACK = (0,0,0)
BLUE = (50,150,255)
GREEN = (50,200,50)
RED = (255,0,0)
PURPLE = (128,0,128)
ORANGE = (255, 165, 0)
YELLOW = (255, 215, 0)
mini = pygame.font.Font("Fonts/MinecraftTen-VGORe.ttf", 25)


WIDTH,HEIGHT = 1250,750

def Draw(screen,data,Units,Enemies,UnitY,EnemyY,UnitCount,EnemyCount,DogHouse,bg,shift,Pause):
    screen.fill(WHITE)
    screen.blit(bg, (0,0))
    screen.blit(bg, (0,shift))
    screen.blit(DogHouse, (1010,103))
    rect_surface = pygame.Surface((WIDTH, 100), pygame.SRCALPHA)
    pygame.draw.rect(rect_surface, (0, 0, 0, 128), rect_surface.get_rect())
    screen.blit(rect_surface, (0, UnitY))
    pygame.draw.rect(screen,BLACK,(0,UnitY+25,WIDTH,500))
    pygame.draw.rect(screen,WHITE,(935,600,175,90))
    DrawPlaceholders(UnitCount, Units, screen, Enemies, data, EnemyY, EnemyCount, UnitY)
    screen.blit(Pause,Pause.get_rect(topleft=(15,15)))


def DrawBaseHealth(screen, UnitBaseHealth, EnemyBaseHealth,HP):
    # Friendly base
    if HP:
        pygame.draw.rect(screen, BLACK, (20, 180, 180, 10))

        pygame.draw.rect(
            screen,
            GREEN if UnitBaseHealth / 5000 > 0.5 else YELLOW if UnitBaseHealth / 5000 > 0.2 else RED,
            (20, 180, 180 * max(0, UnitBaseHealth) / 5000, 10)
        )

        # Enemy base
        pygame.draw.rect(screen, BLACK, (1025, 180, 180, 10))

        pygame.draw.rect(
            screen,
            GREEN if EnemyBaseHealth / 5000 > 0.5 else YELLOW if EnemyBaseHealth / 5000 > 0.2 else RED,
            (1025, 180, 180 * max(0, EnemyBaseHealth) / 5000, 10)
        )


def DrawPlaceholders(UnitCount,Units,screen,Enemies,data,EnemyY,EnemyCount,UnitY):
    for i in range(UnitCount):
        if Units[i].UnitX > 0:
            pygame.draw.rect(screen,RED,(Units[i].UnitX + data["Units"][Units[i].UnitType]["UnitBlindspot"],UnitY,5,5))
            pygame.draw.rect(screen,BLACK,(Units[i].UnitX,UnitY,5,5))
            pygame.draw.rect(screen,GREEN,(Units[i].UnitX + Units[i].Range + data["Units"][Units[i].UnitType]["UnitPierce"],UnitY,5,5))

    for i in range(EnemyCount):
        if Enemies[i].EnemyX < WIDTH:
            pygame.draw.rect(screen,RED,(Enemies[i].EnemyX - data["Enemy"][Enemies[i].EnemyType]["EnemyBlindspot"],EnemyY,5,5))
            pygame.draw.rect(screen,BLACK,(Enemies[i].EnemyX,EnemyY,5,5))
            pygame.draw.rect(screen,GREEN,(Enemies[i].EnemyX - Enemies[i].Range - data["Enemy"][Enemies[i].EnemyType]["EnemyPierce"],EnemyY,5,5))


def DrawHealth(UnitCount,Units,screen,Enemies,data,EnemyY,EnemyCount,UnitY,ShowHP):

    # Friendly cat health bars
    if ShowHP:
        for i in range(UnitCount):
            if Units[i].UnitX > 0:
                unitHealthX = data["Units"][Units[i].UnitType]["UnitHealthBarShiftX"] + Units[i].UnitX-data["Units"][Units[i].UnitType]["UnitSize"] + Units[i].Range + data["Units"][Units[i].UnitType]["UnitPierce"]
                unitHealthY = UnitY + data["Units"][Units[i].UnitType]["UnitHealthBarShiftY"] - data["Units"][Units[i].UnitType]["UnitSize"]
                pygame.draw.rect(screen,BLACK,(unitHealthX,unitHealthY,data["Units"][Units[i].UnitType]["UnitSize"] - Units[i].Range - data["Units"][Units[i].UnitType]["UnitPierce"],8))
                unitHealthRatio = Units[i].UnitHealth/data["Units"][Units[i].UnitType]["UnitHealth"]
                pygame.draw.rect(screen,GREEN if unitHealthRatio > 0.5 else YELLOW if unitHealthRatio > 0.2 else RED,(unitHealthX,unitHealthY,(data["Units"][Units[i].UnitType]["UnitSize"] - Units[i].Range - data["Units"][Units[i].UnitType]["UnitPierce"])*unitHealthRatio,8))

    # Enemy health bars (always visible)
    if ShowHP:
        for i in range(EnemyCount):
            if Enemies[i].EnemyX < WIDTH:
                enemyHealthX = Enemies[i].EnemyX + data["Enemy"][Enemies[i].EnemyType]["EnemyHealthBarShiftX"]
                enemyHealthY = EnemyY + data["Enemy"][Enemies[i].EnemyType]["EnemyHealthBarShiftY"] - data["Enemy"][Enemies[i].EnemyType]["EnemySize"]
                pygame.draw.rect(screen,BLACK,(enemyHealthX,enemyHealthY,data["Enemy"][Enemies[i].EnemyType]["EnemySize"] - Enemies[i].Range - data["Enemy"][Enemies[i].EnemyType]["EnemyPierce"],8))
                enemyHealthRatio = Enemies[i].EnemyHealth/data["Enemy"][Enemies[i].EnemyType]["EnemyHealth"]
                pygame.draw.rect(screen,GREEN if enemyHealthRatio > 0.5 else YELLOW if enemyHealthRatio > 0.2 else RED,(enemyHealthX,enemyHealthY,(data["Enemy"][Enemies[i].EnemyType]["EnemySize"] - Enemies[i].Range - data["Enemy"][Enemies[i].EnemyType]["EnemyPierce"])*enemyHealthRatio,8))


def DrawButtons(screen,UnitButton,UnitButtonSetup,ButtonError,Cooldown,data,FrameRate,AssignedButtonTypes,JewButtonError,JewButtonSetup,Playing,StartButtonSetup):
    pygame.draw.rect(screen,BLACK,(90,515,770,220))
    text1 = ["1","2","3","4","5"]
    text2 = ["6","7","8","9","0"]
    for i in range(5):
        num1 = mini.render(text1[i], True, BLACK)
        num2 = mini.render(text2[i], True, BLACK)
        if ButtonError[i] == False:
            screen.blit(UnitButtonSetup[AssignedButtonTypes[i]], (100 + (150 * i),500 + 25))
        else:
            screen.blit(tint_image_red(UnitButtonSetup[AssignedButtonTypes[i]],0.6), (100 + (150 * i),500 + 25))

        if ButtonError[i+5] == False:
            screen.blit(UnitButtonSetup[AssignedButtonTypes[i+5]], (100 + (150 * i),600 + 25))
        else:
            screen.blit(tint_image_red(UnitButtonSetup[AssignedButtonTypes[i+5]],0.6), (100 + (150 * i),600 + 25))
        screen.blit(num1,num1.get_rect(topleft=(105 + (150 * i),500 + 30)))
        screen.blit(num2,num2.get_rect(topleft=(105 + (150 * i),600 + 30)))
        if Cooldown[i] < data["Units"][AssignedButtonTypes[i]]["UnitCooldown"] * FrameRate:
            full_overlay = pygame.Surface((150, 100), pygame.SRCALPHA)
            full_overlay.fill((0, 0, 0, 100))
            screen.blit(full_overlay, (100 + (150 * i), 500 + 25))

            width = int(150 * Cooldown[i] / (data["Units"][AssignedButtonTypes[i]]["UnitCooldown"] * FrameRate))
            cooldown_surface = pygame.Surface((width, 100), pygame.SRCALPHA)
            cooldown_surface.fill((0, 0, 0, 128))
            screen.blit(cooldown_surface, (100 + (150 * i), 500 + 25))

        # For the second button group (i+5)
        if Cooldown[i+5] < data["Units"][AssignedButtonTypes[i+5]]["UnitCooldown"] * FrameRate:
            full_overlay = pygame.Surface((150, 100), pygame.SRCALPHA)
            full_overlay.fill((0, 0, 0, 100))
            screen.blit(full_overlay, (100 + (150 * i), 600 + 25))

            width = int(150 * Cooldown[i+5] / (data["Units"][AssignedButtonTypes[i+5]]["UnitCooldown"] * FrameRate))
            cooldown_surface = pygame.Surface((width, 100), pygame.SRCALPHA)
            cooldown_surface.fill((0, 0, 0, 128))
            screen.blit(cooldown_surface, (100 + (150 * i), 600 + 25))
    if Playing:
        if JewButtonError == False:
            screen.blit(JewButtonSetup, (900,500))
        else:
            screen.blit(tint_image_red(JewButtonSetup,0.6), (900,500))
    else:
        pygame.draw.rect(screen,BLACK,(935+25,600,175,90))
        screen.blit(StartButtonSetup, (900+25,500))


def tint_image_red(image_surface, tint_intensity):

    tinted = image_surface.copy()

    r = 255
    g = int(255 * (1 - tint_intensity))
    b = int(255 * (1 - tint_intensity))

    tinted.fill((r, g, b, 255), special_flags=pygame.BLEND_RGBA_MULT)

    return tinted


def tint_image_black(image_surface):

    tinted = image_surface.copy()

    tinted.fill((0, 0, 0, 255), special_flags=pygame.BLEND_RGBA_MULT)

    return tinted


def textplacement(screen,data,Money,MoneyLimit,JewButtonLevel):
    largeText = pygame.font.Font('freesansbold.ttf',60)
    MidText = pygame.font.Font('freesansbold.ttf',30)
    MidText2 = pygame.font.Font('freesansbold.ttf',36)
    TextSurf, TextRect = text_objects(str(int(Money)) + "¢/" + str(int(MoneyLimit)) + "¢", largeText)
    TextRect.topright = (WIDTH - 25,20)

    #screen.blit(TextSurf,TextRect)
    screen.blit(render_thick_outlined_text((str(int(Money)) + "¢/" + str(int(MoneyLimit)) + "¢"), largeText, BLACK,WHITE,2),(TextRect))
    if JewButtonLevel < 6:
        screen.blit(render_thick_outlined_text((str(int(MoneyLimit - 1500)) + "¢" ), MidText, BLACK,WHITE,2),(976,685))
    elif JewButtonLevel < 8:
        screen.blit(render_thick_outlined_text((str(int(MoneyLimit - 1500)) + "¢" ), MidText, BLACK,WHITE,2),(966,685))
    else:
        screen.blit(render_thick_outlined_text("Max ¢" , MidText, BLACK,WHITE,2),(976,685))
    screen.blit(render_thick_outlined_text("LeveL " + str(int(JewButtonLevel)), MidText2, BLACK,WHITE,3),(955,510))


def text_objects(text, font):
    textSurface = font.render(text, True, BLACK)
    return textSurface, textSurface.get_rect()


def render_thick_outlined_text(text, font, text_color, outline_color, thickness):
    text_surface = font.render(text, True, text_color)

    # Get the outline shape from the rendered text mask
    mask = pygame.mask.from_surface(text_surface)
    outline_surface = mask.to_surface(setcolor=outline_color, unsetcolor=(0,0,0,0))

    # Create output surface with padding for thickness
    w, h = text_surface.get_size()
    combined = pygame.Surface((w + 2 * thickness, h + 2 * thickness), pygame.SRCALPHA)

    # Draw the outline shifted in all directions
    for dx in range(-thickness, thickness + 1):
        for dy in range(-thickness, thickness + 1):
            if dx*dx + dy*dy <= thickness*thickness:
                combined.blit(outline_surface, (dx + thickness, dy + thickness))

    # Place original text in center
    combined.blit(text_surface, (thickness, thickness))
    return combined