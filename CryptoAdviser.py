## Krrish Gayash
## 7 years old
## Theme of project - "Banking and Finance"
## Name of project - "Crypto Advisor"

import random 
import pygame
import cryptocompare
from pygame.locals import *
import math
pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption("CRYPTO ADVISER")
def text(msg,x,y,color,size):                           #generic funtcion for displaying text on screen  
    fontobj=pygame.font.SysFont("freesans",size)        #font is a class,SysFont and render are methods
    msgobj=fontobj.render(msg,False,color)
    screen.blit(msgobj,(x,y))
x1=340
y1=510
x2=300
y2=300
x3=451
y3=150
x4=132
y4=400
x5=100
y5=100
r1=55
r2=95
r3=100
r4=80
r5=60
dold=0.37
eold=0
bold=0
aold=0
xold=0
while True:
    doge=(cryptocompare.get_price('DOGE', currency='USD'))
    eth=(cryptocompare.get_price('ETH', currency='USD'))
    btc=(cryptocompare.get_price('BTC', currency='USD'))
    ada=(cryptocompare.get_price('ADA', currency='USD'))
    xrp=(cryptocompare.get_price('XRP', currency='USD'))

    dnew=doge["DOGE"]["USD"]
    enew=eth["ETH"]["USD"]
    bnew=btc["BTC"]["USD"]
    anew=ada["ADA"]["USD"]
    xnew=xrp["XRP"]["USD"]

    if dnew>dold:
        r1=r1+1
    else:
        r1=r1-1
        
    if enew>eold:
        r2=r2+1
    else:
        r2=r2-1
        
    if bnew>bold:
        r3=r3+1
    else:
        r3=r3-1
        
    if anew>aold:
        r4=r4+1
    else:
        r4=r4-1
        
    if xnew>xold:
        r5=r5+1
    else:
        r5=r5-1


           
    screen.fill((0,0,0))
    text("Crytpo Universe",200,15,(255,255,255),20)

    pygame.draw.circle(screen,(201,55,255),(x1,y1),r1)
    text("DOGE",x1-10,y1,(255,255,255),20)
    text(str(dnew),x1-10,y1+25,(0,0,0),15)
    pygame.draw.circle(screen,(0,100,255),(x2,y2),r2)
    text("ETH",x2,y2,(255,255,255),20)
    text(str(enew),x2-10,y2+25,(0,0,0),15)
    pygame.draw.circle(screen,(201,0,255),(x3,y3),r3)
    text("BTC",x3,y3,(255,255,255),20)
    text(str(bnew),x3-10,y3+25,(0,0,0),15)
    pygame.draw.circle(screen,(201,55,0),(x4,y4),r4)
    text("ADA",x4,y4,(255,255,255),20)
    text(str(anew),x4-10,y4+25,(0,0,0),15)
    pygame.draw.circle(screen,(155,0,0),(x5,y5),r5)
    text("XRP",x5,y5,(255,255,255),20)
    text(str(xnew),x5-10,y5+25,(0,0,0),15)

    dold=dnew
    eold=enew
    bold=bnew
    aold=anew
    xold=xnew
    pygame.display.update()


    
    for event in pygame.event.get():
        if event.type==QUIT:
             pygame.quit()
             exit
