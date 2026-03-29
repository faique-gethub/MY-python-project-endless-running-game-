#----------------------------------------------------
# 2d endless running game                           -
#Author M.faique                                    -
#Date 31/12/2025                                    -
#----------------------------------------------------
import time
import random
random.seed(time.time())
import pygame
pygame.init()
font=pygame.font.Font(None,36)
screen = pygame.display.set_mode((1600,870))
pygame.display.set_caption("My Game")
clock=pygame.time.Clock()
running=True
x=1600 
y=440
obs_x=0
obs_y=800
x_1=0
y_1=random.randint(500,800)
x_2=0
y_2=random.randint(380,440)
x_3=0
y_3=random.randint(100,300)
score=0
coins=0
lives=3
x_4=random.randint(0,1500)
y_4=random.randint(10,800)
level=1
time=1
speed=0


acceleration=0
earlier_speed=3
speed=earlier_speed
fix_coin_on_level=5
game="end"

try:
    with open("highscore.txt",r)as f:
        highscore=int(f.read())
       
except:
    highscore=0
while running:
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:#detect linux is closing
            running=False
       # if event.type==pygame.KEYDOWN:
        #    if event.key==pygame.K_p:
         #       paused=not paused
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_s:
                
                if game in["end",'RESTART']:
                    x=1600
                    y=440
                    x_1=0
                    x_2=0
                    x_3=0
                    score=0
                    coins=0
                    lives=3
                    level=1
                    time=1
                    speed=0
                    game="playing"
        if event.type==pygame.KEYDOWN and event.key==pygame.K_p:
            if game=="playing":
                game="paused"
            elif game=='paused':
                game='playing'
        
                
    
    
        
              
        
        
    screen.fill((128,128,128))
    #x_1 obstacle
    #pygame.draw.polygon(screen,(255,25,190),[(x_1+50,y_1-40),(x_1+10,y),(x+90,y)])
    
    pygame.draw.rect(screen,(255,0,0),(x_1,y_1,100,40))#screen,(R,G,B),(horizantal distance x,vertical distance y,width,height of rect)
    pygame.draw.circle(screen,(0,0,0),(x_1+20,y_1+50),15)#(screen,(r,g,b),(horizontal x,vertical y),radius)
    pygame.draw.circle(screen,(0,0,0),(x_1+80,y_1+50),15)
    pygame.draw.circle(screen,(255,255,255),(x_1+10,y_1+10),5)
    pygame.draw.circle(screen,(255,255,255),(x_1+10,y_1+30),5)
    #pygame.draw.polygon(screen,(255,25,190),[(x_1+50,y_1-40),(x_1+10,y),(x+90,y)])
    
    pygame.draw.rect(screen,(255,0,0),(x_2,y_2,100,40))#screen,(R,G,B),(horizantal distance x,vertical distance y,width,height of rect)
    pygame.draw.circle(screen,(0,0,0),(x_2+20,y_2+50),15)#(screen,(r,g,b),(horizontal x,vertical y),radius)
    pygame.draw.circle(screen,(0,0,0),(x_2+80,y_2+50),15)
    pygame.draw.circle(screen,(255,255,255),(x_2+10,y_2+10),5)
    pygame.draw.circle(screen,(255,255,255),(x_2+10,y_2+30),5)
       
    #use for background colors i use it
    pygame.draw.polygon(screen,(195,192,190),[(x+0,y+40),(x+100,y+40),(x+50,y-50)])
    pygame.draw.circle(screen,(255,255,0),(x_4,y_4),20)
    pygame.draw.rect(screen,(192,190,190),(x,y,100,40))#screen,(R,G,B),(horizantal distance x,vertical distance y,width,height of rect)
    pygame.draw.circle(screen,(0,0,0),(x+20,y+50),15)#(screen,(r,g,b),(horizontal x,vertical y),radius)
    pygame.draw.circle(screen,(0,0,0),(x+80,y+50),15)
    pygame.draw.circle(screen,(255,255,255),(x+10,y+10),5)
    pygame.draw.circle(screen,(255,255,255),(x+10,y+30),5)
    #polygon (triangle)
    pygame.draw.rect(screen,(255,0,0),(x_3,y_3,100,40))#screen,(R,G,B),(horizantal distance x,vertical distance y,width,height of rect)
    pygame.draw.circle(screen,(0,0,0),(x_3+20,y_3+50),15)#(screen,(r,g,b),(horizontal x,vertical y),radius)
    pygame.draw.circle(screen,(0,0,0),(x_3+80,y_3+50),15)
    pygame.draw.circle(screen,(255,255,255),(x_3+10,y_3+10),5)
    pygame.draw.circle(screen,(255,255,255),(x_3+10,y_3+30),5)
    
    #pygame.draw.rect(screen,(255,0,0),(x_1,y_1,50,50))#screen,(R,G,B),(horizantal distance x,vertical distance y,width,height of rect)
   
    
   
    
    if game=='playing':
        speed=earlier_speed+(level-1)*0.2
        x_2+=(speed+2)
        
        time+=1
        x-=speed
        x_1+=speed
        x_3+=(speed+1)
        score=score+50
        
   
            
                
    
    pygame.draw.circle(screen,(255,255,0),(x_4,y_4),20)
    
    if x_1>=1550:
        x_1=0
        y_1=random.randint(500,800) 
    if x_2>=1550:
        x_2=0
        y_2=random.randint(380,440)
    if x_3>=1550:
        x_3=0
        y_3=random.randint(100,300)
    if(abs(x-x_1)<50 and abs(y-y_1)<50):
        x=1600
        y=440
        lives-=1
    if(abs(x-x_2)<50 and abs(y-y_2)<50):
        x=1600
        y=440
        lives-=1
    if(abs(x-x_3)<50 and abs(y-y_3)<50):
        x=1600
        y=440
        lives-=1
    if(abs(x-x_4)<50 and abs(y-y_4)<50):
        x_4=random.randint(0,1500)
        y_4=random.randint(10,800)
        coins+=1
        print("\a\a\a\a\a\a\a\a\a\a\a\a\a\a\a\a\a\a")
    if lives<=0:
     
        game='gameover'
    
    if(abs(x_1-x_4)<30 and abs(y_1-y_4)<30):
        x_4=random.randint(0,1500)
        y_4=random.randint(10,800)
    if(abs(x_2-x_4)<30 and abs(y_2-y_4)<30):
        x_4=random.randint(0,1500)
        y_4=random.randint(10,800)
    if(abs(x_3-x_4)<30 and abs(y_3-y_4)<30):
        x_4=random.randint(0,1500)
        y_4=random.randint(10,800)
   # if obs_x<x:
   #      obs_x+=20
   #  if obs_y<y:
      #   obs_y+=20
   #  if score>=2000:
       #  pygame.draw.rect(screen,(0,0,0),(obs_x,obs_y,50,50))
       #  obs_x=x+20
       #  obs_y=y-200
   #  if(abs(x-obs_x)<10 and abs(y-obs_y)<10):
      #   lives=0
       #  score=0
        
    if coins>=fix_coin_on_level:
        level+=1
        fix_coin_on_level+=fix_coin_on_level
        
        
        
        
        
                
                
    
    pygame.draw.line(screen,(255,255,255),(0,280),(50,280),5)
    pygame.draw.line(screen,(255,255,255),(100,280),(150,280),5)
    pygame.draw.line(screen,(255,255,255),(200,280),(250,280),5)#(screen,(r,g,b),(x1,y1),(x2,y2),width)
    

    pygame.draw.line(screen,(255,255,255),(300,280),(250,280),5)
    pygame.draw.line(screen,(255,255,255),(400,280),(450,280),5)
    pygame.draw.line(screen,(255,255,255),(500,280),(550,280),5)
    pygame.draw.line(screen,(255,255,255),(600,280),(650,280),5)
    pygame.draw.line(screen,(255,255,255),(700,280),(750,280),5)
    pygame.draw.line(screen,(255,255,255),(800,280),(850,280),5)
    pygame.draw.line(screen,(255,255,255),(900,280),(950,280),5)
    pygame.draw.line(screen,(255,255,255),(1000,280),(1050,280),5)
    pygame.draw.line(screen,(255,255,255),(1100,280),(1150,280),5)
    pygame.draw.line(screen,(255,255,255),(1200,280),(1250,280),5)
    pygame.draw.line(screen,(255,255,255),(1300,280),(1350,280),5)
    pygame.draw.line(screen,(255,255,255),(1400,280),(1450,280),5)
    pygame.draw.line(screen,(255,255,255),(1500,280),(1550,280),5)
    pygame.draw.line(screen,(255,255,255),(1600,280),(1650,280),5)
    pygame.draw.line(screen,(255,255,255),(1650,280),(1700,280),5)
    
    
    pygame.draw.line(screen,(255,255,255),(0,550),(50,550),5)
    pygame.draw.line(screen,(255,255,255),(100,550),(150,550),5)
    pygame.draw.line(screen,(255,255,255),(200,550),(250,550),5)#(screen,(r,g,b),(x1,y1),(x2,y2),width)
    

    pygame.draw.line(screen,(255,255,255),(300,550),(350,550),5)
    pygame.draw.line(screen,(255,255,255),(400,550),(450,550),5)
    pygame.draw.line(screen,(255,255,255),(500,550),(550,550),5)
    pygame.draw.line(screen,(255,255,255),(600,550),(650,550),5)
    pygame.draw.line(screen,(255,255,255),(700,550),(750,550),5)
    pygame.draw.line(screen,(255,255,255),(800,550),(850,550),5)
    pygame.draw.line(screen,(255,255,255),(900,550),(950,550),5)
    pygame.draw.line(screen,(255,255,255),(1000,550),(1050,550),5)
    pygame.draw.line(screen,(255,255,255),(1100,550),(1150,550),5)
    pygame.draw.line(screen,(255,255,255),(1200,550),(1250,550),5)
    pygame.draw.line(screen,(255,255,255),(1300,550),(1350,550),5)
    pygame.draw.line(screen,(255,255,255),(1400,550),(1450,550),5)
    pygame.draw.line(screen,(255,255,255),(1500,550),(1550,550),5)
    pygame.draw.line(screen,(255,255,255),(1600,550),(1650,550),5)
    pygame.draw.line(screen,(255,255,255),(1650,550),(1700,550),5)
    #
    score_text=font.render(f"Score:{score}",True,(255,0,0))
    coins_text=font.render(f"Coins:{coins}",True,(255,0,0))
    lives_text=font.render(f"Lives:{lives}",True,(255,0,0))
    screen.blit(score_text,(20,10))
    screen.blit(coins_text,(300,10))
    screen.blit(lives_text,(550,10))
    level_text=font.render(f"level:{level}",True,(255,0,0))
    screen.blit(level_text,(800,10))
    time_text=font.render(f"time:{time}",True,(255,0,0))
    screen.blit(time_text,(1000,10))
    speed_text=font.render(f"speed:{level}",True,(255,0,0))
    screen.blit(speed_text,(1200,10))
    
    
    #screen.blit(screen,(400,600))
    if x>=1550:x=1550 
    if x<=10:
        x=13
        #y=440
    if y>=810:y=790
    if y<=10:y=30

    keys=pygame.key.get_pressed()#this function is use for constant key functions of the pygame
    if keys[pygame.K_RIGHT]:
        x+=6
    if keys[pygame.K_LEFT]:
        x-=6
    if keys[pygame.K_UP]:
        y-=40
    if keys[pygame.K_DOWN]:
        y+=48
    if game=='paused':
        pause_text=font.render("PAUSED-PRESS P",True,(255,255,0))
        screen.blit(pause_text,(600,400))
        
    
    if game=='end':
        start_text=font.render("game START  s",True,(255,255,0))
        screen.blit(start_text,(600,400))
    if game=='gameover':
        gameover_text=font.render("GAME OVER-PRESS S TO RESTART",True,(255,0,0))
        screen.blit(gameover_text,(600,400))
        if score>highscore:
            highscore=score
            with open("highscore.txt",'w')as f:
                f.write(str(highscore))
        
   
   
    
        
            
    pygame.display.flip()#pygame doesnot have the capacity of showing automatically that you draw;flip() function make it visible 
    clock.tick(60)#controls the frame rate  that i
pygame.quit()#it closed the linux safely
