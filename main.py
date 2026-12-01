import pygame
from objects import Background, MainCar, Scorecard, Obstacle, Title
pygame.init()
pygame.mixer.init()
clock=pygame.time.Clock()
#sizes
w=800
h=500
size=(w,h)
#define screen
screen=pygame.display.set_mode(size)
bg=pygame.Surface(size,pygame.SRCALPHA)
bc = Background(bg)
#define cars
whip1= MainCar(1)
whip2= MainCar(2)
players=1
scorecard= Scorecard()
cars= []
#define sounds
car_sound=pygame.mixer.Sound("car_sound.wav")
car_sound.set_volume(0.8)
crash=pygame.mixer.Sound("crash.wav")
crash.set_volume(0.8)
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)
#define title, score, and loop conditions
title1 = Title(w/2,h/2-50,"Welcome to Highway Racer \nPress 1 for One Player \n Press 2 for Two Player")
highscore=0
running=1
running1=0
running2=0
gameactive=1
exploded1time=0
exploded2time=0
n1=0
n2=0
#pygame.mixer.music.load()
while gameactive:
    #title loop
    while running:
        bg.fill((25, 194, 188))
        screen.blit(bg,(0,0))
        title1.draw(screen)
        pygame.display.flip()
        events = pygame.event.get()
        #event checks deciding if game is one player or two
        for e in events:
            if e.type == pygame.QUIT:
                running = 0 
                gameactive = 0
                pygame.quit()
                continue
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_2:
                    players=2
                    whip2.y=250
                    whip2.speed=10
                else:
                    players = 1
            
                #initiates game loop    
                running1=1
                running = 0
                best_score=0
                car_sound.play()
                
                
    #game loop
    while running1:
        clock.tick(60)
        best_score+=1
        
        #update bg
        bc.update(best_score)
        scorecard.update(best_score,highscore)
        
        screen.blit(bg,(0,0))
        whip1.draw(screen)
        if players ==2:
            whip2.draw(screen)
        
        bc.draw(screen)
        scorecard.draw(screen)
        if best_score % 150 == 0:#creating cars
            car=Obstacle()
            cars.append(car)
        
        
        
        events=pygame.event.get()
        whip1.update(events)
        if players == 2:
            whip2.update(events)
        for car in cars:
            car.update()
            car.draw(screen)
            if whip1.rect.colliderect(car.rect) and n1==0:#collision checks
                if players == 1:
                    n2=2
                whip1.explode()
                whip1.draw(screen)
                n1=1
                exploded1time=best_score
                print('whip 1 collide')
                crash.play()
                

            
                
            if whip2.rect.colliderect(car.rect) and n2==0:#collision checks
                whip2.explode()
                exploded2time=best_score
                n2=1
                print("whip2 collide")
                crash.play()
        #despawns crashed cars

        if best_score-exploded1time >=50 and n1==1:
            whip1.y=-100
            whip1.speed=0
            n1=2
                
        if best_score-exploded2time>=50 and n2==1:
            whip2.y=-100
            whip2.speed=0
            n2=2
        #if both cars crashed and despawned   
        if n1==2 and n2==2:
            running1 = 0
            car_sound.stop()
            cars.clear()
            #finds best score
            if exploded2time>exploded1time:
                best_score=exploded2time
            else:
                best_score=exploded1time
            #initiates end screen       
            if best_score > highscore:
                highscore = best_score
                title2 = Title(w/2,h/2-50,f"Your score is {best_score}\nNew Highscore!\nTo Retry press Space")
            else:
                title2 = Title(w/2,h/2-50,f"Your score is {best_score}\nTo Retry press Space")
            running2=1
                
        for e in events:
            if e.type==pygame.QUIT:
                gameactive=0
                running1 = 0
                pygame.quit()
                continue
        whip1.draw(screen)
        whip2.draw(screen)
        pygame.display.flip()
    #end screen loop
    while running2:
        best_score=0
        bg.fill((25, 194, 188))
        screen.blit(bg,(0,0))
        title2.draw(screen)
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            
            if e.type == pygame.QUIT:
                gameactive = 0
                pygame.quit()

                
            #resets to home screen, resets cars to playable status   
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    running=1
                    running2=0
                    whip1.y=250
                    whip1.speed=10
                    whip1.fix()
                    whip2.fix()
                    exploded1time=0
                    exploded2time=0
                    n1=0
                    n2=0
        

pygame.quit()