import pygame
import json
import os
import random

with open("CharacterDataSheet.json", "r") as file:
    data = json.load(file)

if not pygame.get_init():
    pygame.init()
WIDTH,HEIGHT = 1250,750
screen = pygame.display.set_mode((WIDTH,HEIGHT))


class Enemy:
    
    DuckWalk = [pygame.transform.scale(pygame.image.load('Duck/duck0.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck1.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck2.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck3.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck4.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck5.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck6.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                    pygame.transform.scale(pygame.image.load('Duck/duck7.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"]))]
    DuckAtk = [pygame.transform.scale(pygame.image.load('Duck/duckatk0.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Duck/duckatk1.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Duck/duckatk2.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"]))]
    DuckPost = [pygame.transform.scale(pygame.image.load('Duck/duckatk3.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Duck/duckatk4.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Duck/duckatk5.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Duck/duckatk6.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Duck/duckatk7.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"]))]

    PigWalk = [pygame.transform.scale(pygame.image.load('Pig/pig0.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pig1.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pig2.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pig3.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pig4.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pig5.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pig6.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),]
    PigAtk = [pygame.transform.scale(pygame.image.load('Pig/pigatk00.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk01.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk02.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk03.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk04.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk05.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk06.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk07.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk08.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk09.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk10.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk11.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk12.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk13.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Pig/pigatk14.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"]))]
    PigPost = [pygame.transform.scale(pygame.image.load('Pig/pigatk15.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pigatk16.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pigatk17.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pigatk18.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pigatk19.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pigatk20.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Pig/pigatk01.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"])),]

    SwordWalk = [pygame.transform.scale(pygame.image.load('SwordMonkey/sword0.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/sword1.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/sword2.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/sword3.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/sword4.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/sword5.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),]
    SwordAtk = [pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk00.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk01.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk02.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk03.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk04.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk05.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk06.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk07.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk08.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk08.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk08.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk08.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk09.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),]
    SwordPost = [pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk10.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk11.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk12.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk13.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"])),]


    WizWalk = [pygame.transform.scale(pygame.image.load('WizardMonkey/wiz0.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wiz1.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wiz2.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wiz3.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wiz4.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wiz5.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),]
    WizAtk = [pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk00.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk01.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk02.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk03.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk04.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk05.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk06.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk07.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk08.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),]
    WizPost = [pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk09.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk10.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk11.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk12.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk13.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk14.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk15.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('WizardMonkey/wizatk16.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"])),]

    WitchWalk = [pygame.transform.scale(pygame.image.load('Witch/witch0.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Witch/witch1.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Witch/witch2.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Witch/witch3.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),]
    WitchAtk = [pygame.transform.scale(pygame.image.load('Witch/witchatk00.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk01.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk02.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk03.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk04.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk05.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk06.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk07.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk08.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk09.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk10.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Witch/witchatk11.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),]
    WitchPost = [pygame.transform.scale(pygame.image.load('Witch/witchatk12.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Witch/witchatk13.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Witch/witchatk14.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Witch/witchatk15.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"])),]

    EarthWalk = [pygame.transform.scale(pygame.image.load('EarthMonkey/earth0.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earth1.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earth2.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earth3.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earth4.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earth5.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),]
    EarthAtk = [pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk00.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk01.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk02.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk03.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk04.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk05.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk06.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk07.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk08.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk09.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk10.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk11.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk12.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk13.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk14.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk15.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk16.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk17.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk18.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk19.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk20.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),]
    EarthPost = [pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk21.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk22.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk23.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk24.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk25.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk26.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk27.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),
                 pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk00.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"])),]


    DoomWalk = [pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom1.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom2.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom3.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom4.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom5.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),]
    DoomAtk = [pygame.transform.scale(pygame.image.load('Doom/doomatk00.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk01.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk02.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk03.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk04.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk05.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk06.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk07.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk08.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk09.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk10.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk11.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk12.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk13.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk14.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk15.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk16.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk17.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk18.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk19.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk20.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk21.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk22.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk23.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk24.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk25.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk26.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk27.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk28.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk29.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk30.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk31.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk32.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk33.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk34.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk35.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk36.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk37.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk38.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk39.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk40.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk41.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk42.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
               pygame.transform.scale(pygame.image.load('Doom/doomatk43.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),]
    DoomPost = [pygame.transform.scale(pygame.image.load('Doom/doomatk44.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doomatk45.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doomatk46.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doomatk47.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doomatk48.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doomatk49.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),
                pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"])),]

    EnemyWalkAnimations = [DuckWalk,PigWalk,SwordWalk,WizWalk,WitchWalk,EarthWalk,DoomWalk]
    EnemyAtkAnimations = [DuckAtk,PigAtk,SwordAtk,WizAtk,WitchAtk,EarthAtk,DoomAtk]
    EnemyPostAnimations = [DuckPost,PigPost,SwordPost,WizPost,WitchPost,EarthPost,DoomPost]

    def __init__(self,data):
        self.EnemyX = WIDTH
        self.EnemyType = 0
        self.EnemyAnimation = 0
        self.EnemyAtkAnimation = 0
        self.EnemyPostAnimation = 99999999
        self.EnemyCooldown = 0
        self.EnemyHealth = 0
        self.FrameRate = 60
        self.Range = data["Enemy"][self.EnemyType]["EnemyRange"] + random.randint(-2, 2)
        self.EnemyAttacking = False
        self.EnemyPostAnimating = False

    def drawWalk(self):
        frame_idx = int(self.EnemyAnimation * 12 / self.FrameRate) % len(self.EnemyWalkAnimations[self.EnemyType])
        return self.EnemyWalkAnimations[self.EnemyType][frame_idx]

    def drawAtk(self):
        frame_idx = int(self.EnemyAtkAnimation * 12 / self.FrameRate) % len(self.EnemyAtkAnimations[self.EnemyType])
        if frame_idx < 1 and data["Enemy"][self.EnemyType]["EnemyPause"] == "True":
            frame_idx = 1
        return self.EnemyAtkAnimations[self.EnemyType][frame_idx]

    def drawPost(self):
        frame_idx = int(self.EnemyPostAnimation * 12 / self.FrameRate) % len(self.EnemyPostAnimations[self.EnemyType])
        return self.EnemyPostAnimations[self.EnemyType][frame_idx]

    def drawStand(self):
        return self.EnemyAtkAnimations[self.EnemyType][0]

    def spawn(self):
        self.Range = data["Enemy"][self.EnemyType]["EnemyRange"] + random.randint(-2, 2)
        self.EnemyAttacking = False
        self.EnemyAnimation = 0
        self.EnemyAtkAnimation = 0
        self.EnemyPostAnimation = 99999999
        self.EnemyCooldown = 0
        self.EnemyPostAnimating = False
