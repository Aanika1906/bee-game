import pgzrun
import random


TITLE="Collect the flowers :)"
WIDTH=500  
HEIGHT=500
message=""
score=0
gameover=False


bees=Actor("bee.png")
bees.pos=10,10
flower=Actor("flower.png")
flower.pos=100,100
def draw():
    screen.clear()
    screen.blit("background.png",(0,0))
    bees.draw()
    flower.draw()
    screen.draw.text(message,(10,10),color="purple",fontsize=30)
    if gameover:
        screen.fill("yellow")
        screen.draw.text("GAME OVER",(250,250),color="purple",fontsize=30)

def timer():
    global gameover
    gameover=True


def update():
    if keyboard.left:
        bees.x=bees.x-2
    if keyboard.right:
        bees.x=bees.x+2
    if keyboard.up:
        bees.y=bees.y-2
    if keyboard.down:
        bees.y=bees.y+2
    flowerscollected=bees.colliderect(flower)
    if flowerscollected:
        global score
        global message
        flower.x=random.randint(30,400)
        flower.y=random.randint(30,400)
        score=score+2
        message="Your score is "+str(score)
       

    

clock.schedule(timer,60)

pgzrun.go()