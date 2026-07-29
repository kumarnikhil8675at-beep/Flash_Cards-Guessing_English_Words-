from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"
one_record={}
 
# <--------------Logic------------>
try:
    df=pd.read_csv('./data/words_to_learn.csv')
except FileNotFoundError:
    df=pd.read_csv('./data/french_words.csv')
finally:
    df_todic=df.to_dict(orient="records")

def right():
    df_todic.remove(one_record)
    dataframe=pd.DataFrame(df_todic)
    dataframe.to_csv('./data/words_to_learn.csv',index=False)
    change()

def change():
    global one_record,flip_timer
    window.after_cancel(flip_timer)
    word=random.choice(df_todic)
    canva.itemconfig(canva_bg,image=front_bg)
    canva.itemconfig(language,text="English",fill="black")
    canva.itemconfig(content,text=word["English"],fill="black")
    canva.itemconfig(Title,text="Guess The Word",fill="red")
    one_record=word
    flip_timer=window.after(3000,back)

def back():
    canva.itemconfig(canva_bg,image=back_bg)
    canva.itemconfig(language,text="French",fill="white")
    canva.itemconfig(Title,text="Is Your Guess Correct ?",fill="yellow")
    canva.itemconfig(content,text=one_record["French"],fill="white")


# <-------------------UI------------------------>

window=Tk()
window.title("Flash Card Learning")
window.config(padx=50, pady=50,bg=BACKGROUND_COLOR)

flip_timer=window.after(3000,back)
back_bg=PhotoImage(file="./images/card_back.png")
front_bg=PhotoImage(file="./images/card_front.png")

canva=Canvas(width=810,height=550,bg=BACKGROUND_COLOR,highlightthickness=0)
canva_bg=canva.create_image(406,280,image=front_bg)
Title=canva.create_text(405,80,text="Title",font=("Arial",40,"bold"))
language=canva.create_text(405,175,text="language",font=("Arial",20,"bold"))
content=canva.create_text(405,300,text="content",font=("Arial",30,"bold"))
canva.grid(row=1,column=1,columnspan=2)

right_bg=PhotoImage(file="./images/right.png")
right_button=Button(image=right_bg,highlightthickness=0,command=right)
right_button.grid(row=2,column=1)

wrong_bg=PhotoImage(file="./images/wrong.png")
wrong_button=Button(image=wrong_bg,highlightthickness=0,command=change)
wrong_button.grid(row=2,column=2)


change()
    
window.mainloop()