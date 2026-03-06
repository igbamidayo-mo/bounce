from tkinter import *
import random

import time

f = Tk()
f.title('BALL AND PADDLE')
f.resizable(0,0)
f.wm_attributes('-topmost',1)
d = Canvas(f, width = 500, height = 400, bd = 0, highlightthickness = 0)
d.pack()
f.update()

class Ball:
    def __init__(self, d, paddle, score, color):
        self.d = d
        self.paddle = paddle
        self.score = score
        self.b = d.create_oval(10, 10, 25, 25, fill = color)
        self.d.move(self.b, 240, 190)
        h = [-3, -2, -1, 1, 2, 3]
        random.shuffle(h)
        self.x = h[0]
        self.y = -3
        self.d_height = self.d.winfo_height()
        self.d_width = self.d.winfo_width()
        self.hit_bottom = False

    def hit_paddle(self, loc):
        paddle_loc = self.d.coords(self.paddle.b)
        if loc[2] >= paddle_loc[0] and loc[0] <= paddle_loc[2]:
            if loc[3] >= paddle_loc[1] and loc[3] <= paddle_loc[3]:
                self.x += self.paddle.x
                self.score.hit()
                return True
        return False 

    def draw(self):
        self.d.move(self.b, self.x, self.y)
        loc = self.d.coords(self.b)
        if loc[1] <= 0:
            self.y = 3
        if loc[3] >= self.d_height:
            self.hit_bottom = True
        if self.hit_paddle(loc) == True:
            self.y = -3
        if loc[0] <= 0:
            self.x = 3
        if loc[2] >= self.d_width:
            self.x = -3
        print(loc)

class Paddle:
    def __init__(self,d,color):
        self.d = d
        self.b = d.create_rectangle(0, 0, 100, 10,fill = color)
        self.d.move(self.b, 200, 300)
        self.x = 0
        self.d_width = self.d.winfo_width()
        self.started = False
        self.d.bind_all('<KeyPress-Left>', self.move_left)
        self.d.bind_all('<KeyPress-Right>', self.move_right)
        self.d.bind_all('<Button-1>',self.start_game)
        
    def draw(self):
        self.d.move(self.b, self.x, 0)
        loc = self.d.coords(self.b)
        if loc[0] <= 0:
            self.x = 0
        elif loc[2] >= self.d_width:
            self.x = 0

    def move_left(self, event):
        self.x = -4

    def move_right(self, event):
        self.x = 4

    def start_game(self, event):
        self.started = True

class Score:
    def __init__(self, d, color):
        self.score = 0
        self.d = d
        self.b = d.create_text(450, 10, text = self.score, fill = color)


    def hit(self):
        self.score += 1
        self.d.itemconfig(self.b, text = self.score)

score = Score(d, 'green')
paddle = Paddle(d, 'red')
ball = Ball(d, paddle, score, 'yellow')
game_over_text = d.create_text(250, 200, text = 'GAME OVER', font = ('Arial', 24, 'bold'), state = 'hidden') 

while 1:
    if ball.hit_bottom == False and paddle.started == True:
        ball.draw()
        paddle.draw()
    if ball.hit_bottom == True:
        time.sleep(1)
        d.itemconfig(game_over_text, state = 'normal')
    f.update_idletasks()
    f.update()
    time.sleep(0.01)
        
