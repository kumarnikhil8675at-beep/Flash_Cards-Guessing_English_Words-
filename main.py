from tkinter import *
import pandas as pd

BACKGROUND_COLOR = "#B1DDC6"
index=0

# <-------------------UI------------------------>

window=Tk()
window.title("Flash Card Learning")
window.config(padx=50, pady=50,bg=BACKGROUND_COLOR)

back_bg=PhotoImage(file="./images/card_back.png")

front_bg=PhotoImage(file="./images/card_front.png")
canva=Canvas(width=810,height=550,bg=BACKGROUND_COLOR,highlightthickness=0)
canva_bg=canva.create_image(406,280,image=front_bg)
language=canva.create_text(405,175,text="language",font=("Arial",20,"bold"))
content=canva.create_text(405,300,text="content",font=("Arial",30,"bold"))
canva.grid(row=1,column=1,columnspan=2)



wrong_bg=PhotoImage(file="./images/wrong.png")
wrong_button=Button(image=wrong_bg,highlightthickness=0)
wrong_button.grid(row=2,column=2)

# <-------------------------->
df=pd.read_csv('./data/french_words.csv')

def change(index):
    if index<len(df):
        canva.itemconfig(canva_bg,image=front_bg)
        canva.itemconfig(language,text="English")
        canva.itemconfig(content,text=df.loc[index]["English"])
        window.after(3000,back,index)

def back(index):
    canva.itemconfig(canva_bg,image=back_bg)
    canva.itemconfig(language,text="French")
    canva.itemconfig(content,text=df.loc[index]["French"])

def next():
    global index
    index +=1
    change(index)

change(index)

right_bg=PhotoImage(file="./images/right.png")
right_button=Button(image=right_bg,highlightthickness=0,command=next)
right_button.grid(row=2,column=1)
    
window.mainloop()