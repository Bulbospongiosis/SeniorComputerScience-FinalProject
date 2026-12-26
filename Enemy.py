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
    
    DuckWalk = [pygame.transform.scale(pygame.image.load(f'Duck/duck{i}.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"]))
                for i in range(8)]
    DuckAtk = [pygame.transform.scale(pygame.image.load(f'Duck/duckatk{i}.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"]))
               for i in range(3)]
    DuckPost = [pygame.transform.scale(pygame.image.load(f'Duck/duckatk{i}.png').convert_alpha(), (data["Enemy"][0]["EnemySize"], data["Enemy"][0]["EnemySize"]))
                for i in range(3, 8)]


    PigWalk = [pygame.transform.scale(pygame.image.load(f'Pig/pig{i}.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"]))
               for i in range(7)]
    PigAtk = [pygame.transform.scale(pygame.image.load(f'Pig/pigatk{i:02}.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"]))
              for i in range(15)]
    PigPost = [pygame.transform.scale(pygame.image.load(f'Pig/pigatk{i:02}.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"]))
               for i in range(15, 21)] + [pygame.transform.scale(pygame.image.load('Pig/pigatk01.png').convert_alpha(), (data["Enemy"][1]["EnemySize"], data["Enemy"][1]["EnemySize"]))]


    SwordWalk = [pygame.transform.scale(pygame.image.load(f'SwordMonkey/sword{i}.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"]))
                 for i in range(6)]
    SwordAtk = [pygame.transform.scale(pygame.image.load(f'SwordMonkey/swordatk{i:02}.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"]))
                for i in range(9)] + [pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk08.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"]))] * 3 + [pygame.transform.scale(pygame.image.load('SwordMonkey/swordatk09.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"]))]
    SwordPost = [pygame.transform.scale(pygame.image.load(f'SwordMonkey/swordatk{i:02}.png').convert_alpha(), (data["Enemy"][2]["EnemySize"], data["Enemy"][2]["EnemySize"]))
                 for i in range(10, 14)]


    WizWalk = [pygame.transform.scale(pygame.image.load(f'WizardMonkey/wiz{i}.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"]))
               for i in range(6)]
    WizAtk = [pygame.transform.scale(pygame.image.load(f'WizardMonkey/wizatk{i:02}.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"]))
              for i in range(9)]
    WizPost = [pygame.transform.scale(pygame.image.load(f'WizardMonkey/wizatk{i:02}.png').convert_alpha(), (data["Enemy"][3]["EnemySize"], data["Enemy"][3]["EnemySize"]))
               for i in range(9, 17)]


    WitchWalk = [pygame.transform.scale(pygame.image.load(f'Witch/witch{i}.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"]))
                 for i in range(4)]
    WitchAtk = [pygame.transform.scale(pygame.image.load(f'Witch/witchatk{i:02}.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"]))
                for i in range(12)]
    WitchPost = [pygame.transform.scale(pygame.image.load(f'Witch/witchatk{i:02}.png').convert_alpha(), (data["Enemy"][4]["EnemySize"], data["Enemy"][4]["EnemySize"]))
                 for i in range(12, 16)]


    EarthWalk = [pygame.transform.scale(pygame.image.load(f'EarthMonkey/earth{i}.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"]))
                 for i in range(6)]
    EarthAtk = [pygame.transform.scale(pygame.image.load(f'EarthMonkey/earthatk{i:02}.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"]))
                for i in range(21)]
    EarthPost = [pygame.transform.scale(pygame.image.load(f'EarthMonkey/earthatk{i:02}.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"]))
                 for i in range(21, 28)] + [pygame.transform.scale(pygame.image.load('EarthMonkey/earthatk00.png').convert_alpha(), (data["Enemy"][5]["EnemySize"], data["Enemy"][5]["EnemySize"]))]


    DoomWalk = [pygame.transform.scale(pygame.image.load(f'Doom/doom{i}.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"]))
                for i in range(6)]
    DoomAtk = [pygame.transform.scale(pygame.image.load(f'Doom/doomatk{i:02}.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"]))
               for i in range(44)]
    DoomPost = [pygame.transform.scale(pygame.image.load(f'Doom/doomatk{i:02}.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"]))
                for i in range(44, 50)] + [pygame.transform.scale(pygame.image.load('Doom/doom0.png').convert_alpha(), (data["Enemy"][6]["EnemySize"], data["Enemy"][6]["EnemySize"]))] * 12
    
    
    LuzaWalk = [pygame.transform.scale(pygame.image.load(f'Luza/luza{i:02}.png').convert_alpha(), (data["Enemy"][7]["EnemySize"], data["Enemy"][7]["EnemySize"]))
                for i in range(66)]

    LuzaAtk = [pygame.transform.scale(pygame.image.load(f'Luza/luzaatk{i:02}.png').convert_alpha(), (data["Enemy"][7]["EnemySize"], data["Enemy"][7]["EnemySize"]))
               for i in range(31)]

    LuzaPost = [pygame.transform.scale(pygame.image.load(f'Luza/luzaatk{i:02}.png').convert_alpha(), (data["Enemy"][7]["EnemySize"], data["Enemy"][7]["EnemySize"]))
                for i in range(31, 51)]


    EvaWalk = [pygame.transform.scale(pygame.image.load(f'Eva/eva{i:02}.png').convert_alpha(), (data["Enemy"][8]["EnemySize"], data["Enemy"][8]["EnemySize"]))
                for i in range(61)]

    EvaAtk = [pygame.transform.scale(pygame.image.load(f'Eva/evaatk{i:02}.png').convert_alpha(), (data["Enemy"][8]["EnemySize"], data["Enemy"][8]["EnemySize"]))
                for i in range(29)]

    EvaPost = [pygame.transform.scale(pygame.image.load(f'Eva/evaatk{i:02}.png').convert_alpha(), (data["Enemy"][8]["EnemySize"], data["Enemy"][8]["EnemySize"]))
                for i in range(29, 71)]
    
    EnemyWalkAnimations = [DuckWalk,PigWalk,SwordWalk,WizWalk,WitchWalk,EarthWalk,DoomWalk,LuzaWalk,EvaWalk]
    EnemyAtkAnimations = [DuckAtk,PigAtk,SwordAtk,WizAtk,WitchAtk,EarthAtk,DoomAtk,LuzaAtk,EvaAtk]
    EnemyPostAnimations = [DuckPost,PigPost,SwordPost,WizPost,WitchPost,EarthPost,DoomPost,LuzaPost,EvaPost]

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
