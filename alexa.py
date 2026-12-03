from tkinter import *
from PIL import ImageTk, Image
import random

#read jokes from file
with open("randomJokes.txt", "r", encoding="utf-8") as file:
    jokes=file.readlines()

#pick joke
def next_joke():
    joke=random.choice(jokes).strip()
    setup,punchline=joke.split("?",1)
    joke_label.config(text=setup+"?")
    punchline_label.config(text="")
    current_punchline.set(punchline)
    alexa_button.place_forget()
    punchline_button.place(x=260,y=320)
    if setup.lower().startswith("why"):
        punchline_button.config(text="Why?")
    elif setup.lower().startswith("what"):
        punchline_button.config(text="What?")
    else:
        punchline_button.config(text="next")

#show punchline
def show_punchline():
    punchline_label.config(text=current_punchline.get())
    punchline_button.place_forget()
    alexa_button.place(x=210,y=320)

root=Tk()
root.title("Alexa Tell Me a Joke")
root.geometry("500x600")


current_punchline=StringVar()

img=ImageTk.PhotoImage(Image.open("phone.png"))
background=Label(root,image=img)
background.place(x=100,y=0)
#title
Label(root,text="Alexa, tell me a joke!",font=("Jersey 10 Regular",25)).place(x=150,y=80)

#joke setup
joke_label=Label(root,text="",font=("Jersey 10 Regular",20),wraplength=450,bg='#49dc6e')
joke_label.place(x=50,y=150)

#punchline
punchline_label=Label(root,text="",font=("Jersey 10 Regular",15),wraplength=450,bg='#49dc6e')
punchline_label.place(x=50,y=220)

#buttons
#puncline button, had the ask button first but it looked ugly so i switched them
punchline_button=Button(root,text="",command=show_punchline,font=("Jersey 10 Regular",15),bg='#abddfe')
punchline_button.place(x=280,y=320)
#ask button
alexa_button=Button(root,text="Alexa tell me a Joke",bg='#abddfe',font=("Jersey 10 Regular",15),command=next_joke)
alexa_button.place(x=210,y=320)


Button(root,text="Quit",command=root.destroy).place(x=450,y=520)

root.mainloop()