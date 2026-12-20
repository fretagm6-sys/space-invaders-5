import pygame
import os

WIDTH=900
HEIGHT=500


YELLOW_HIT=pygame.USEREVENT+1
RED_HIT=pygame.USEREVENT+2


FPS=60
WHITE=(255,255,255)
BLACK=(0,0,0)
RED=(255,0,0)
GREEN=(0,255,0)
BLUE=(0,0,255)
YELLOW=(250,200,0)


BULLET_HIT_SOUND=pygame.mixer.Sound("sounds/Grenade+1mp3")
BULLET_FIRE_SOUND=pygame.mixerSound("sounds/GunSilencer.mp3")
HEALTH_FONT=pygame.font.SysFont("comicsans",40)
WINNER_FONT=pygame.font.SysFont("comicsans",100)

WIN=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("First Game!")

BULLET_VEL=7
MAX_BULLETS=3

WHITE=(255,255,255)
Yellow_spaceship=pygame.image.load(os.path.join("images","spaceship_yellow.png"))
Yellow_ship=pygame.transform.rotate(pygame.transform.scale(Yellow_spaceship,(50,50)),90)
Red_spaceship=pygame.image.load(os.path.join("images","spaceship_red.png"))
Red_ship=pygame.transform.rotate(pygame.transform.scale(Red_spaceship,(50,50)),270)
spaces=pygame.image.load(os.path.join("images","background.png"))
BULLET_VEL=7
MAX_BULLETS=3


Border=pygame.Rect(WIDTH//2-5,0,10,HEIGHT)
def draw_window(red,red_bullets,yellow,yellow_bullets):
    WIN.blit(spaces,(0,0))
    WIN.blit(Yellow_ship,(yellow.x,yellow.y))
    WIN.blit(Red_ship,(red.x,red.y))
    pygame.draw.rect(WIN,BLACK,Border)
    red_health_text=HEALTH_FONT.render("HEALTH:"+str(red_health),1,WHITE)
    yellow_health_text=HEALTH_FONT.render("HEALTH:"+str(yellow_health),1,WHITE)
    for bullet in red_bullets:
        pygame.draw.rect(WIN,RED,bullet)
    for bullet in yellow_bullets:
        pygame.draw.rect(WIN,YELLOW,bullet)

    pygame.display.update()
def yellow_ship_movement(keys_pressed,yellow):
    if keys_pressed[pygame.K_a]and yellow.x>0:
        yellow.x-=5
    if keys_pressed[pygame.K_d]and yellow.x+yellow.width<Border.x:
        yellow.x+=5
    if keys_pressed[pygame.K_w]and yellow.y>0:
        yellow.y-=5
    if keys_pressed[pygame.K_s]and yellow.y+yellow.height<HEIGHT:
        yellow.y+=5

def red_ship_movement(keys_pressed,red):
    if keys_pressed[pygame.K_LEFT]and red.x>Border.x+Border.width:
        red.x-=5
    if keys_pressed[pygame.K_RIGHT]and red.x+red.width<WIDTH:
       red.x+=5
    if keys_pressed[pygame.K_UP]and red.y>0:
        red.y-=5
    if keys_pressed[pygame.K_DOWN]and red.y+red.height<HEIGHT:
        red.y+=5

def bullets_movement(red,red_bullets,yellow,yellow_bullets):
    for bullet in yellow_bullets:
        bullet.x+=BULLET_VEL
        if red.colliderect(bullet):
            yellow_bullets.remove(bullet)
            pygame.event.post(pygame.event.Event(RED_HIT))
        elif bullet.x>WIDTH:
            yellow_bullets.remove(bullet)

    for bullet in red_bullets:
        bullet.x-=BULLET_VEL
        if yellow.colliderect(bullet):
            red_bullets.remove(bullet)
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
        elif bullet.x<0:
           red_bullets.remove(bullet)
        



def main():
    red=pygame.Rect(700,300,50,50)
    yellow=pygame.Rect(100,300,50,50)
    red_bullets=[]
    red_health=10
    yellow_bullets=[]
    yellow_health=10
    clock=pygame.time.Clock()
    run=True
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_LCTRL:
                    bullet=pygame.Rect(yellow.x+yellow.width,yellow.y+yellow.height//2-2,10,5)
                    yellow_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()
                if event.key==pygame.K_RCTRL:
                    bullet=pygame.Rect(red.x,red.y+red.height//2-2,10,5)
                    red_bullets.append(bullet)
                    BULLET_FIRE_SOUND.play()  
            if event.type==RED_HIT:
                red_health-=1
                BULLET_HIT_SOUND.play()
            if event.type==YELLOW_HIT:
                yellow_health-=1
                BULLET_HIT_SOUND.play()
                    
        keys_pressed=pygame.key.get_pressed()
        yellow_ship_movement(keys_pressed,yellow)
        red_ship_movement(keys_pressed,red)
        bullets_movement(red,red_bullets,yellow,yellow_bullets)
        draw_window(red,red_bullets,yellow,yellow_bullets)
        
    pygame.quit()

if __name__ == "__main__":
    main()

