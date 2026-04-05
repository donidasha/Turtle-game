import pygame as pg
import random

# Создадим класс для персонажа
class Turtle(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        
        self.image = pg.image.load("images/turtle.png")
        self.image = pg.transform.scale(self.image, (80, 80))
        self.image = pg.transform.flip(self.image, True, False)
        self.rect = self.image.get_rect()
        
        self.rect.x = 25
        self.rect.y = 25

    def update(self):
        # Список нажатых клавиш
        keys = pg.key.get_pressed()
        if keys[pg.K_LEFT] and self.rect.x > 0:
            self.rect.x -=1
            
        if keys[pg.K_RIGHT] and self.rect.right < WINDOW_WIDTH:
            self.rect.x +=1
        if keys[pg.K_UP] and self.rect.y > -30:
            self.rect.y -=1
        if keys[pg.K_DOWN] and self.rect.bottom < WINDOW_HIGHT:
            self.rect.y +=1
            
class Apple(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        
        self.image = pg.image.load("images/apple.png")
        self.image = pg.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        
        self.rect.center = (WINDOW_WIDTH//2, WINDOW_HIGHT//2)


pg.init()

# Создаём игровой дисплей
WINDOW_WIDTH = 600
WINDOW_HIGHT = 300

screen = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HIGHT))
pg.display.set_caption('Hungry Turtle!')

# Устанавливаем FPS
FPS = 60
clock = pg.time.Clock()

score = 0

font = pg.font.Font(None, 40)

# Создадим обьект
turtle = Turtle()
apple = Apple()

# Игровой цикл
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    turtle.update()
    # Фон игры
    screen.fill("orange")
    # Отрисовка персонажей
    screen.blit(turtle.image, turtle.rect)
    screen.blit(apple.image, apple.rect)

    score_text = font.render(str(score), True, "red")
    screen.blit(score_text, (10, 10))
    # Приверяем колизию двух спрайтов
    if turtle.rect.colliderect(apple.rect):
        score +=1
        print(score)
        # Перемщаем яблоко на случайную точку
        x = random.randint(0, WINDOW_WIDTH - apple.rect.w)
        y = random.randint(0, WINDOW_HIGHT - apple.rect.h)
        apple.rect.x = x
        apple.rect.y = y
    # Обновляем экран
    pg.display.flip()
    clock.tick(FPS)
    
# Выход из игры    
pg.quit()

