# ¡Crea tu propio juego de disparos!

from pygame import *
from random import randint
from time import time as timer
mixer.init()
mixer.music.load('fire.ogg')
mixer.music.play()


puntuacion = 0

fire_sound = mixer.Sound('fire.ogg')

img_back = "galaxy.jpg"
img_hero = "rocket.png"

win_width = 700
win_height = 500
display.set_caption("Tirador")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), ( win_width, win_height))



# clase padre para otros objetos
class GameSprite(sprite.Sprite):
    # constructor de clase
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        # llamamos al constructor de la clase (Sprite):
        sprite.Sprite.__init__(self)

        # cada objeto debe almacenar una propiedad image
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        # cada objeto debe almacenar la propiedad rect en la cual está inscrito
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    # método que dibuja al personaje en la ventana
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


# clase del jugador principal
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet("bullet.png"  , self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

lost = 0
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        if self.rect.y > win_height:
            self.rect.x = randint(60, win_width - 80)
            self.rect.y = 0
            lost = lost + 1 

class Enemy2(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        if self.rect.y > win_height:
            self.rect.x = randint(60, win_width - 80)
            self.rect.y = 0

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()



font.init()
font1 = font.Font(None, 36)

monster1 = Enemy("ufo.png", randint(60, win_width - 80), 0, 60,60, 7)
monster2 =  Enemy("ufo.png", randint(60, win_width - 80), 0, 60,60, 6)
monster3 =  Enemy("ufo.png", randint(60, win_width - 80), 0, 60,60, 3)
monster4=  Enemy("ufo.png", randint(60, win_width - 80), 0, 60,60, 2)
monster5=  Enemy("ufo.png", randint(60, win_width - 80), 0, 60,60, 1) 

asteroide1 = Enemy2("asteroid.png", randint(60, win_width - 80), 0, 60,60, 9)
asteroide2 =  Enemy2("asteroid.png", randint(60, win_width - 80), 0, 60,60, 6)
asteroide3 =  Enemy2("asteroid.png", randint(60, win_width - 80), 0, 60,60, 5)


monsters = sprite.Group()
monsters.add(monster1)
monsters.add(monster2)
monsters.add(monster3)
monsters.add(monster4)
monsters.add(monster5)

asteroides = sprite.Group()
asteroides.add(asteroide1)
asteroides.add(asteroide2)
asteroides.add(asteroide3)


bullets = sprite.Group()
player = Player("rocket.png", 10, 450, 70, 50, 15)

finish = False
run = True
clock = time.Clock()
FPS = 60
rel_time = False
num_fire = 0
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False

        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                player.fire()
                if num_fire < 5 and rel_time == False:
                    num_fire = num_fire + 1 
                    fire_sound.play()
                    player.fire() 

                if num_fire >= 5 and rel_time == False :
                    last_time = timer()
                    rel_time = True 

                if rel_time == True: 
                    now_time = timer()

                    if now_time - last_time < 3:
                        pass

                    else: 
                        num_time = 0
                        rel_time = False 
    if not finish:
        text_lose = font1.render(
    "Fallados:" + str(lost), 1, (255, 255, 255)
)   

        puntos = font1.render(
    "puntuacion:" + str(puntuacion), 1, (255, 255, 255)
)
        
        window.blit(background, (0, 0))
        window.blit(text_lose, (15, 15))
        window.blit(puntos, (15, 35))
        player.reset()
        player.update()
        monsters.draw(window)
        bullets.draw(window)
        asteroides.draw(window)
        bullets.update()
        monsters.update()
        asteroides.update()
        sprites_list = sprite.groupcollide(monsters, bullets, True, True)
        for c in sprites_list:
            monster = Enemy("ufo.png", randint(60, win_width - 80), 0, 60,60, 10)
            monsters.add(monster)
            puntuacion = puntuacion + 1

        if puntuacion >= 20:
            finish = True

        if lost >= 5:
            finish = True

        for c in monsters:
            if sprite.spritecollide(player, monsters, False):
                finish = True

        for c in asteroides:
            if sprite.spritecollide(player, asteroides, False):
                finish = True

        display.update()
    time.delay(50) 