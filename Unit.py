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

    JohnWalk = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"]))]
    JohnAtk = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"]))]
    JohnPost = [pygame.transform.scale(pygame.image.load('__Pngs__/cat.png').convert_alpha(), (data["Units"][0]["UnitSize"], data["Units"][0]["UnitSize"]))]
    
##############################################################
    CatWalk = [pygame.transform.scale(pygame.image.load('Cat/cat0.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Cat/cat1.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Cat/cat2.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Cat/cat3.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Cat/cat4.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Cat/cat5.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Cat/cat6.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"]))]
                        
    CatAtk = [pygame.transform.scale(pygame.image.load('Cat/cattack0.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
              pygame.transform.scale(pygame.image.load('Cat/cattack1.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
              pygame.transform.scale(pygame.image.load('Cat/cattack2.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
              pygame.transform.scale(pygame.image.load('Cat/cattack3.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
              pygame.transform.scale(pygame.image.load('Cat/cattack4.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"]))
              ]
    CatPost = [pygame.transform.scale(pygame.image.load('Cat/cattack5.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Cat/cattack6.png').convert_alpha(), (data["Units"][1]["UnitSize"], data["Units"][1]["UnitSize"]))]
##########################################################
    TankWalk = [pygame.transform.scale(pygame.image.load('Tank/tank0.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank1.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank2.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank3.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank4.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank5.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank6.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Tank/tank7.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))]
                        
    TankAtk = [pygame.transform.scale(pygame.image.load('Tank/tankatk0.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk1.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk2.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk3.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk4.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))
                ]
                
    TankPost = [pygame.transform.scale(pygame.image.load('Tank/tankatk5.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk6.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk6.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk6.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk6.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tank/tankatk7.png').convert_alpha(), (data["Units"][2]["UnitSize"], data["Units"][2]["UnitSize"]))]

##########################################################
    DivaWalk = [pygame.transform.scale(pygame.image.load('Diva/diva0.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva1.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva2.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva3.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva4.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva5.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva6.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/diva7.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))]
                        
    DivaAtk = [pygame.transform.scale(pygame.image.load('Diva/divaatk00.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk01.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk02.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk03.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk04.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk05.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk06.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk07.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk08.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk08.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk08.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Diva/divaatk09.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                                ]
                
    DivaPost = [pygame.transform.scale(pygame.image.load('Diva/divaatk10.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/divaatk11.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/divaatk12.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/divaatk13.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/divaatk14.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/divaatk14.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Diva/divaatk15.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),                                              
                    pygame.transform.scale(pygame.image.load('Diva/divaatk15.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"])),                           
                    pygame.transform.scale(pygame.image.load('Diva/divaatk16.png').convert_alpha(), (data["Units"][3]["UnitSize"], data["Units"][3]["UnitSize"]))]                       

##########################################################
    BombWalk = [pygame.transform.scale(pygame.image.load('Bomb/bomb0.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Bomb/bomb1.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Bomb/bomb2.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Bomb/bomb3.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                    pygame.transform.scale(pygame.image.load('Bomb/bomb4.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"]))
                    ]
                        
    BombAtk = [pygame.transform.scale(pygame.image.load('Bomb/bombatk00.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk01.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk02.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk03.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk04.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk05.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk06.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk07.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk08.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk09.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                                ]
                
    BombPost = [pygame.transform.scale(pygame.image.load('Bomb/bombatk10.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk11.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk12.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk13.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk14.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk15.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk16.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk17.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk18.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Bomb/bombatk19.png').convert_alpha(), (data["Units"][4]["UnitSize"], data["Units"][4]["UnitSize"]))]                       
 #######################################
 # 
    TankmanWalk = [pygame.transform.scale(pygame.image.load('Tankman/tankman0.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tankman/tankman1.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tankman/tankman2.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tankman/tankman3.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"]))]
                    
    TankmanAtk = [pygame.transform.scale(pygame.image.load('Tankman/tankmanatk00.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk01.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk02.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk03.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk04.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk05.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk06.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk07.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk08.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk09.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk10.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk11.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk12.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),]
    TankmanPost = [pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk13.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk14.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk15.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk16.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk17.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk18.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),
                   pygame.transform.scale(pygame.image.load('Tankman/tankmanatk19.png').convert_alpha(), (data["Units"][5]["UnitSize"], data["Units"][5]["UnitSize"])),]
                        

###################################

    FishWalk = [pygame.transform.scale(pygame.image.load('Fish/fish0.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish1.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish2.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish3.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish4.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish5.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish6.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fish7.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"]))]
    FishAtk = [pygame.transform.scale(pygame.image.load('Fish/fishatk00.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk01.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk02.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk03.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk04.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk05.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk06.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk07.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk08.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk09.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk10.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk11.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk12.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk13.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk14.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk15.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Fish/fishatk16.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),]
    FishPost = [pygame.transform.scale(pygame.image.load('Fish/fishatk17.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk18.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk19.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk20.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk21.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk22.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk23.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk24.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk25.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk26.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk27.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk28.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk29.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk30.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk30.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk30.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk30.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk31.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk32.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk33.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Fish/fishatk34.png').convert_alpha(), (data["Units"][6]["UnitSize"], data["Units"][6]["UnitSize"])),]
    
    RocketWalk = [pygame.transform.scale(pygame.image.load('Rocket/rocket0.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocket1.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocket2.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),]
                        
    RocketAtk = [
                 pygame.transform.scale(pygame.image.load('Rocket/rocketatk01.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                ]
    RocketPost = [pygame.transform.scale(pygame.image.load('Rocket/rocketatk02.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk03.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk04.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk05.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk06.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk07.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk08.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk09.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk10.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk11.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk12.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk13.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk14.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk15.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),
                  pygame.transform.scale(pygame.image.load('Rocket/rocketatk16.png').convert_alpha(), (data["Units"][7]["UnitSize"], data["Units"][7]["UnitSize"])),]

    TitanWalk = [
                pygame.transform.scale(pygame.image.load('Titan/titan0.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titan1.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titan2.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titan3.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titan4.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                ]
    TitanAtk = [
                pygame.transform.scale(pygame.image.load('Titan/titanatk00.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk01.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk02.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk03.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk04.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk05.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk06.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk07.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk08.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk09.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk10.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk11.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk12.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk13.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk14.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk15.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk16.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk17.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk18.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk19.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk20.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk21.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk22.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk23.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk24.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk25.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk26.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk27.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk28.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk29.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk30.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk31.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk32.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk33.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk34.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk35.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk36.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk37.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk38.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                
                ]
    TitanPost = [
                pygame.transform.scale(pygame.image.load('Titan/titanatk39.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk40.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk41.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk42.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk43.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk44.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk45.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk46.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk47.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk48.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk49.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk50.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk51.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk52.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk53.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk54.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk55.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk56.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk57.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk58.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk59.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk60.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk61.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk62.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk63.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk64.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Titan/titanatk65.png').convert_alpha(), (data["Units"][8]["UnitSize"], data["Units"][8]["UnitSize"])),
                ]
    

    PawnWalk = [pygame.transform.scale(pygame.image.load('Pawn/pawn0.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),]
    PawnAtk = [pygame.transform.scale(pygame.image.load('Pawn/pawnatk00.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk01.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk02.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk03.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk04.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk05.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk06.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk07.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk08.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk09.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Pawn/pawnatk10.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),]
    PawnPost = [pygame.transform.scale(pygame.image.load('Pawn/pawnatk11.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Pawn/pawnatk12.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Pawn/pawnatk13.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Pawn/pawnatk14.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Pawn/pawnatk15.png').convert_alpha(), (data["Units"][9]["UnitSize"], data["Units"][9]["UnitSize"])),]


    TungWalk = [pygame.transform.scale(pygame.image.load('Tung/tung00.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung01.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung02.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung03.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung04.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung05.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung06.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung07.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung08.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung09.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung10.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung11.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung12.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung13.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung14.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tung15.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),]
    TungAtk = [pygame.transform.scale(pygame.image.load('Tung/tungatk0.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Tung/tungatk1.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
               pygame.transform.scale(pygame.image.load('Tung/tungatk2.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),]
    TungPost = [pygame.transform.scale(pygame.image.load('Tung/tungatk3.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tungatk4.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),
                pygame.transform.scale(pygame.image.load('Tung/tungatk5.png').convert_alpha(), (data["Units"][10]["UnitSize"], data["Units"][10]["UnitSize"])),]
    WalkAnimations = [JohnWalk,CatWalk,TankWalk,DivaWalk,BombWalk,TankmanWalk,FishWalk,RocketWalk,TitanWalk,PawnWalk,TungWalk]
    AtkAnimations = [JohnAtk,CatAtk,TankAtk,DivaAtk,BombAtk,TankmanAtk,FishAtk,RocketAtk,TitanAtk,PawnAtk,TungAtk]
    PostAnimations = [JohnPost,CatPost,TankPost,DivaPost,BombPost,TankmanPost,FishPost,RocketPost,TitanPost,PawnPost,TungPost]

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