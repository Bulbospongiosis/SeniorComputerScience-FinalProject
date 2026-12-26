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
class Unit:
    JohnWalk = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"]))
                for i in range(2)]
    JohnAtk = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"]))]
    JohnPost = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"]))]


    CatWalk = [pygame.transform.scale(pygame.image.load(f'Cat/cat{i}.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"]))
               for i in range(7)]
    CatAtk = [pygame.transform.scale(pygame.image.load(f'Cat/cattack{i}.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"]))
              for i in range(5)]
    CatPost = [pygame.transform.scale(pygame.image.load(f'Cat/cattack{i}.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"]))
               for i in range(5, 7)]


    TankWalk = [pygame.transform.scale(pygame.image.load(f'Tank/tank{i}.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))
                for i in range(8)]
    TankAtk = [pygame.transform.scale(pygame.image.load(f'Tank/tankatk{i}.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))
               for i in range(5)]
    TankPost = [pygame.transform.scale(pygame.image.load(f'Tank/tankatk{i}.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))
                for i in range(5, 8)] + [pygame.transform.scale(pygame.image.load('Tank/tankatk6.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))] * 3 + [pygame.transform.scale(pygame.image.load('Tank/tankatk7.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))]


    DivaWalk = [pygame.transform.scale(pygame.image.load(f'Diva/diva{i}.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))
                for i in range(8)]
    DivaAtk = [pygame.transform.scale(pygame.image.load(f'Diva/divaatk{i:02}.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))
               for i in range(9)] + [pygame.transform.scale(pygame.image.load('Diva/divaatk08.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))] * 2 + [pygame.transform.scale(pygame.image.load('Diva/divaatk09.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))]
    DivaPost = [pygame.transform.scale(pygame.image.load(f'Diva/divaatk{i:02}.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))
                for i in range(10, 15)] + [pygame.transform.scale(pygame.image.load('Diva/divaatk14.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))] + [pygame.transform.scale(pygame.image.load('Diva/divaatk15.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))] * 2 + [pygame.transform.scale(pygame.image.load('Diva/divaatk16.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))]


    BombWalk = [pygame.transform.scale(pygame.image.load(f'Bomb/bomb{i}.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"]))
                for i in range(5)]
    BombAtk = [pygame.transform.scale(pygame.image.load(f'Bomb/bombatk{i:02}.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"]))
               for i in range(10)]
    BombPost = [pygame.transform.scale(pygame.image.load(f'Bomb/bombatk{i:02}.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"]))
                for i in range(10, 20)]


    TankmanWalk = [pygame.transform.scale(pygame.image.load(f'Tankman/tankman{i}.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))
                   for i in range(4)]
    TankmanAtk = [pygame.transform.scale(pygame.image.load(f'Tankman/tankmanatk{i:02}.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))
                  for i in range(10)] + [pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))] * 6 + [pygame.transform.scale(pygame.image.load(f'Tankman/tankmanatk{i:02}.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))
                  for i in range(10, 14)]
    TankmanPost = [pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))] * 8 + [pygame.transform.scale(pygame.image.load(f'Tankman/tankmanatk{i:02}.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))
                  for i in range(14, 20)]


    FishWalk = [pygame.transform.scale(pygame.image.load(f'Fish/fish{i}.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))
                for i in range(8)]
    FishAtk = [pygame.transform.scale(pygame.image.load(f'Fish/fishatk{i:02}.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))
               for i in range(10)] + [pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))] * 5 + [pygame.transform.scale(pygame.image.load(f'Fish/fishatk{i:02}.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))
               for i in range(10, 17)]
    FishPost = [pygame.transform.scale(pygame.image.load(f'Fish/fishatk{i:02}.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))
                for i in range(17, 30)] + [pygame.transform.scale(pygame.image.load('Fish/fishatk30.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))] * 3 + [pygame.transform.scale(pygame.image.load(f'Fish/fishatk{i:02}.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))
                for i in range(31, 35)]


    RocketWalk = [pygame.transform.scale(pygame.image.load(f'Rocket/rocket{i}.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"]))
                  for i in range(3)]
    RocketAtk = [pygame.transform.scale(pygame.image.load('Rocket/rocketatk01.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"]))]
    RocketPost = [pygame.transform.scale(pygame.image.load(f'Rocket/rocketatk{i:02}.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"]))
                  for i in range(2, 17)]


    TitanWalk = [pygame.transform.scale(pygame.image.load(f'Titan/titan{i}.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"]))
                 for i in range(5)]
    TitanAtk = [pygame.transform.scale(pygame.image.load(f'Titan/titanatk{i:02}.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"]))
                for i in range(39)]
    TitanPost = [pygame.transform.scale(pygame.image.load(f'Titan/titanatk{i:02}.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"]))
                 for i in range(39, 66)]


    PawnWalk = [pygame.transform.scale(pygame.image.load('Pawn/pawn0.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"]))]
    PawnAtk = [pygame.transform.scale(pygame.image.load(f'Pawn/pawnatk{i:02}.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"]))
               for i in range(11)]
    PawnPost = [pygame.transform.scale(pygame.image.load(f'Pawn/pawnatk{i:02}.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"]))
                for i in range(11, 16)]


    TungWalk = [pygame.transform.scale(pygame.image.load(f'Tung/tung{i:02}.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"]))
                for i in range(16)]
    TungAtk = [pygame.transform.scale(pygame.image.load(f'Tung/tungatk{i}.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"]))
               for i in range(3)]
    TungPost = [pygame.transform.scale(pygame.image.load(f'Tung/tungatk{i}.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"]))
                for i in range(3, 6)]

    BahaWalk = [pygame.transform.scale(pygame.image.load(f'Baha/baha{i:02}.png').convert_alpha(), (data["Units"][11]["UnitSize"], data["Units"][11]["UnitSize"]))
                for i in range(30)]
    BahaAtk = [pygame.transform.scale(pygame.image.load(f'Baha/bahaatk{i:02}.png').convert_alpha(), (data["Units"][11]["UnitSize"], data["Units"][11]["UnitSize"]))
                for i in range(3)]
    BahaPost = [pygame.transform.scale(pygame.image.load(f'Baha/bahaatk{i:02}.png').convert_alpha(), (data["Units"][11]["UnitSize"], data["Units"][11]["UnitSize"]))
                for i in range(3, 47)]
    
    WalkAnimations = [JohnWalk,CatWalk,TankWalk,DivaWalk,BombWalk,TankmanWalk,FishWalk,RocketWalk,TitanWalk,PawnWalk,TungWalk,BahaWalk]
    AtkAnimations = [JohnAtk,CatAtk,TankAtk,DivaAtk,BombAtk,TankmanAtk,FishAtk,RocketAtk,TitanAtk,PawnAtk,TungAtk,BahaAtk]
    PostAnimations = [JohnPost,CatPost,TankPost,DivaPost,BombPost,TankmanPost,FishPost,RocketPost,TitanPost,PawnPost,TungPost,BahaPost]

    def __init__(self,data):
        self.UnitX = 0
        self.UnitType = 0
        self.UnitAnimation = 0
        self.UnitAtkAnimation = 0
        self.UnitPostAnimation = 99999999
        self.UnitCooldown = 0
        self.UnitHealth = 0
        self.FrameRate = 60
        self.Range = data["Units"][self.UnitType]["UnitRange"] + random.randint(-2, 2)
        self.UnitAttacking = False
        self.UnitPostAnimating = False

    def drawWalk(self):
        frame_idx = int(self.UnitAnimation * 12 / self.FrameRate) % len(self.WalkAnimations[self.UnitType])
        return self.WalkAnimations[self.UnitType][frame_idx]

    def drawAtk(self):
        frame_idx = int(self.UnitAtkAnimation * 12 / self.FrameRate) % len(self.AtkAnimations[self.UnitType])
        if frame_idx < 1 and data["Units"][self.UnitType]["UnitPause"] == "True":
            frame_idx = 1
        return self.AtkAnimations[self.UnitType][frame_idx]

    def drawPost(self):
            frame_idx = int(self.UnitPostAnimation * 12 / self.FrameRate) % len(self.PostAnimations[self.UnitType])
            return self.PostAnimations[self.UnitType][frame_idx]

    def drawStand(self):
        return self.AtkAnimations[self.UnitType][0]

    def spawn(self):
        self.Range = data["Units"][self.UnitType]["UnitRange"] + random.randint(-2, 2)
        self.UnitAttacking = False
        self.UnitAnimation = 0
        self.UnitAtkAnimation = 0
        self.UnitPostAnimation = 99999999
        self.UnitCooldown = 0
        self.UnitPostAnimating = False