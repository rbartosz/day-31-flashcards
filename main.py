from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"

#-------------- DATA ----------#
current_card = {}
to_learn = {}
try:
    data = pandas.read_csv("data/worlds_to_learn.csv")
except FileNotFoundError:
    org_data = pandas.read_csv("data/french_words.csv")
    to_learn = org_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")

def next_card():
    global current_card, timer
    window.after_cancel(timer)
    current_card = random.choice(to_learn)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    canvas.itemconfig(canvas_img, image=img3)
    timer = window.after(3000, func=flip_card)

def flip_card():
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")
    canvas.itemconfig(canvas_img, image=img4)

#-------------- SAVING PROGRESS ----------#
def is_known():
    to_learn.remove(current_card)
    data = pandas.DataFrame(to_learn)
    data.to_csv("data/worlds_to_learn.csv", index=False)
    next_card()

#-------------- GUI ----------#
window = Tk()
window.title("Flashcards")
window.configure(background=BACKGROUND_COLOR)
window.config(padx=50, pady=50)

img3 = PhotoImage(file="images/card_front.png")
img4 = PhotoImage(file="images/card_back.png")
canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas_img = canvas.create_image(400, 263, image=img3)
card_title = canvas.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
card_word = canvas.create_text(400, 263, text="Word", font=("Ariel", 60, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

img = PhotoImage(file="images/right.png")
red_button = Button(image=img, highlightthickness=0, command=is_known)
red_button.grid(row=1, column=0)

img2 = PhotoImage(file="images/wrong.png")
green_button = Button(image=img2, highlightthickness=0, command=next_card)
green_button.grid(row=1, column=1)

timer = window.after(3000, func=flip_card)
next_card()
window.mainloop()