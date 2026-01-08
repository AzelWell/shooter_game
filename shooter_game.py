from pygame import *
from random import randint
from time import sleep
window = display.set_mode((700,500))

display.set_caption('Mengejar')
background = transform.scale(image.load('galaxy.jpg'),(700,500))
fps = time.Clock()
window.blit(background,(0,0))
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

class GameSprite(sprite.Sprite):
    def __init__(self,width,height,img,x,y,speed):
        super().__init__()
        self.image = transform.scale(image.load(img), (width,height))
        self.x = x
        self.y = y
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.direction = 'right'
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(GameSprite):
    def update(self):
        key_pressed = key.get_pressed()
        if key_pressed[K_LEFT] and self.rect.x >5:
            self.rect.x -= self.speed
        if key_pressed[K_RIGHT] and self.rect.x < 700 - 80:
            self.rect.x += self.speed
    def fire(self):
        b = Bullet(100,100,'bullet.png',self.rect.x,self.rect.y - 60,5)
        bullets.add(b) 
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global miss
        if self.rect.y >= 500:
            miss += 1
            self.rect.x = randint(65,700-65)
            self.rect.y = 0
class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill()
miss = 0
score = 0
enemys = sprite.Group()
bullets = sprite.Group()
for e in range(1,5):
    enemy = Enemy(65,65,'monster.png',randint(65,700),0,randint(3,6))
    enemys.add(enemy)


font.init()
font1 = font.Font(None,36)
font2 = font.Font(None,74)

game_over = False

fire_sound = mixer.Sound('fire.ogg')

p1 = Player(65,65,'Jet.png',318,420,10)
game = True
while game is True:
    for e in event.get():
        if e.type == QUIT:
            game = False

        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                p1.fire()
                fire_sound.play()
    if game_over != True:
        window.blit(background,(0,0))
        p1.reset()
        p1.update()

        bullets.draw(window)
        bullets.update()

        enemys.draw(window)
        enemys.update()
        text_miss = font1.render('Missed:'+ str(miss),1,(255,0,0))
        window.blit(text_miss,(65,100))
        text_score = font1.render('Score:'+ str(score),1,(0,255,0))
        window.blit(text_score,(65,120))
        fps.tick(60)
        display.update()

    if miss > 5:
        text_lose = font2.render('You Lose', 1, (255,0,0))
        window.blit(text_lose,(200,100))
        display.update()
        sleep(4)
        game = False 

    if score > 10:
        text_win = font2.render('You Win', 1, (0,255,0))
        window.blit(text_win,(200,100))
        display.update()
        sleep(4)
        game = False 

    collides = sprite.groupcollide(enemys,bullets,True,True)
    for c in collides:
        score += 1
        enemy = Enemy(65,65,'monster.png',randint(65,700),0,randint(3,6))
        enemys.add(enemy)

