import pygame
import random
pygame.init()

RED=(255,0,0)
BLUE=(0,0,255)
GREEN=(0,255,0)
OLO=(0,255,255)
BLACK=(0,0,0)

speed = 10
count = 0
score = 0
num = 0

font=pygame.font.SysFont(None,50, True,True)

width = 800
height = 600

balloon = pygame.mixer.Sound(r"E:\python\pygame\games\balloon.mp3")
lost = pygame.mixer.Sound(r"E:\python\pygame\games\lost_ball.wav")
you_lose=pygame.mixer.Sound(r"E:\python\pygame\games\you_lose.mp3")
won=pygame.mixer.Sound(r"E:\python\pygame\games\winner_sound.mp3")

display = pygame.display.set_mode((width, height))
running = True

y=550
x=random.randint(50,750)

font = pygame.font.SysFont(None, 50, False, True)

image=pygame.image.load(r"E:\python\pygame\games\you_win.jpg")
image=pygame.transform.scale(image,(800,400))

clock = pygame.time.Clock()

radius=30

while running:
    clock.tick(10)
        
    display.fill((0, 0, 0))
    y=y-speed
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            distance = ((mouse_x - x)**2 + (mouse_y - y)**2)**0.5

            if distance <= radius:
                balloon.play()
                x = random.randint(50, 750)
                y = height - radius
                score += 1
                num += 1

                if num % 5 == 0:
                    speed += 3

    if y < 0:
        x = random.randint(50, 750)
        y = height - radius
        count += 1
        lost.play()
        score-=1

        if count % 5 == 0:
            speed -= 3
    
    if count>=1 and score<=0:
        display.fill((255,255,255))
        lose=font.render("You lose",True,(255,0,0))
        you_lose.play()
        display.blit(lose,(325,300))
        pygame.display.update()
        pygame.time.delay(1500)
        running=False
    if score>=10:
        display.fill((255,255,255))
        display.blit(image,(0,100))
        won.play()
        pygame.display.update()
        pygame.time.delay(5000)
        running=False
       
    text = font.render(f"Score: {score}", True, (255, 255, 255))


    display.blit(text, (0, 0))
    pygame.display.update()
    pygame.draw.circle(display,(255,255,255), (x, y), radius)
    pygame.display.update()

pygame.quit()
