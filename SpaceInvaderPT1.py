import math 
import random 
import pygame 
from pygame import mixer 
pygame.init()
screen = pygame.display.set_mode((700, 400))
background = pygame.image.load('bg.png')
mixer.music.load('background.wav')
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)
PlayerIMG = pygame.image.load('player.png')
PlayerX = 450
PlayerY= 460
PlayerX_change = 0
enemyIMG = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6
for i in range(num_of_enemies):
    enemyIMG.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, 636))
    enemyY.append(random.randint(40, 140))
    enemyX_change.append(4)
bulletIMG = pygame.image.load('bullet.png')
bulletX = 0
bulletY = 380
bulletX_change = 0
bulletY_change = 10
bullet_state = "Ready"
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
testX = 10
testY = 10
over_font = pygame.font.Font("freesansbold.ttf", 64)
def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (124, 243, 132))
    screen.blit(score, (x, y))
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (143, 243, 132))
    screen.blit(over_text, (150, 200))
def player(x, y):
    screen.blit(PlayerIMG, (x, y))
def enemy(x,y, i):
    screen.blit(enemyIMG[i], (x,y))
def fire_bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletIMG, (x+16, y+10))
def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(math.pow(enemyX-bulletX, 2)+(math.pow(enemyY-bulletY, 2)))
    if distance<27:
        return True
    else:
        return False