import pgzrun,random,pyautogui
game_over = False
score=0
WIDTH,HEIGHT=pyautogui.size()
print(pyautogui.size())
spike=Actor('spike')
spike.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
tom=Actor("tom")
tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
jerry=Actor("jerry")
jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
print("tom")
message=("Catch jerry and don't be caught by spike!")
def draw():

    screen.blit("bg1.jpg",(0,0))
    tom.draw()
    jerry.draw()
    spike.draw()
    screen.draw.text(message,(50,50))
    screen.draw.text("score="+str(score),(55,80))
def update():
    global message,score
    if game_over== False:
        if keyboard.left:
            tom.x-=10
        if keyboard.right:
            tom.x+=10
        if keyboard.up:
            tom.y-=10
        if keyboard.down:
            tom.y+=10

        if tom.colliderect(jerry):
            message=("You caught jerry")
            jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            spike.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            score=score+10
    
        elif tom.colliderect(spike):
            message=("You have been caught by spike!")
            spike.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
            score=score-10
        else:
            message="Try catching jerry and avoid being caught by spike"

def game_end():
    global message,game_over
    game_over=True
    print('Game over')
    if score >= 100:
        message='You have done a great job!'
    elif score >= 50:
        message='It was a good game!'
    else:
        message='Try again'
clock.schedule(game_end,30.0)
pgzrun.go()