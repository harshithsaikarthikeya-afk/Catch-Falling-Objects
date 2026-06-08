from tkinter import *
import random

root = Tk()
root.title("Catch the Falling Objects")
root.geometry("500x500")

canvas = Canvas(root, width=500, height=500, bg="white")
canvas.pack()

score = 0

basket = canvas.create_rectangle(200, 450, 300, 480, fill="blue")

ball_x = random.randint(20, 480)
ball = canvas.create_oval(ball_x, 20, ball_x+30, 50, fill="red")

score_label = Label(root, text="Score: 0", font=("Arial", 12))
score_label.pack()

def move_left(event):
    canvas.move(basket, -20, 0)

def move_right(event):
    canvas.move(basket, 20, 0)

def fall():
    global score, ball

    canvas.move(ball, 0, 10)

    ball_pos = canvas.coords(ball)
    basket_pos = canvas.coords(basket)

    if ball_pos[3] >= basket_pos[1]:
        if basket_pos[0] <= ball_pos[0] <= basket_pos[2]:
            score += 1
            score_label.config(text=f"Score: {score}")

        canvas.delete(ball)

        x = random.randint(20, 450)
        ball = canvas.create_oval(x, 20, x+30, 50, fill="red")

    root.after(100, fall)

root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

fall()

root.mainloop()
