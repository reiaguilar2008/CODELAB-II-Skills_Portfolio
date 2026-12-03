
from tkinter import*
from PIL import ImageTk, Image


def switch_to_frame(frame):
    global current_difficulty
    frame.tkraise()
    if frame==easypage:
        current_difficulty="easy"
    elif frame==medpage:
        current_difficulty="medium"
    elif frame==hardpage:
        current_difficulty="hard"
    else:
        current_difficulty=""

#switch to next question
def next_question(questions,difficulty):
    number=question_number[difficulty]
    questions[number].place_forget()
    number +=1
    question_number[difficulty]=number
    if number<len(questions):
        if difficulty=="easy":
            questions[number].place(x=190,y=200)
        else:
            questions[number].place(x=90,y=200)
    else:
        switch_to_frame(scorepages[scores[difficulty]])

#score counter
def check_answer(questions,difficulty,answerbox, answers):
    number=question_number[difficulty]
    answer=answerbox.get().strip()
    if answer=="":
        return
    if not answer.isdigit():
        warning.place(x=190,y=360)
        warning.lift()
        return
    warning.place_forget()
    if answer==str(answers[number]):
        scores[difficulty]+=1
    answerbox.delete(0,END)
    next_question(questions,difficulty)

#was using switch to frame for my quit button and it wouldn't erase the progress  so im making this
def quit_quiz(questions,difficulty,answerbox):
    questions[question_number[difficulty]].place_forget()
    question_number[difficulty]=0
    scores[difficulty]=0
    if difficulty=="easy":
        questions[0].place(x=190,y=200)
    else:
        questions[0].place(x=90,y=200)
    answerbox.delete(0,END)
    warning.place_forget()
    switch_to_frame(firstpage)

def enter_submit(event):
    if current_difficulty=="easy":
        check_answer(easyquestions,"easy",easyanswer,easy_answers)
    elif current_difficulty=="medium":
        check_answer(mediumquestions,"medium",mediumanswer,medanswers)
    elif current_difficulty=="hard":
        check_answer(hardquestions,"hard",hardanswer,hardanswers)


def try_again():
    for difficulty,questions,answerbox in [
        ("easy",easyquestions,easyanswer),
        ("medium",mediumquestions,mediumanswer),
        ("hard",hardquestions,hardanswer)
    ]:
        for question in questions:
            question.place_forget()

        question_number[difficulty]=0
        scores[difficulty]=0
        if difficulty=="easy":
            questions[0].place(x=190,y=200)
        else:
            questions[0].place(x=90,y=200)
        answerbox.delete(0,END)

    warning.place_forget()
    switch_to_frame(firstpage)

    
root = Tk()
root.title("Math Quiz")
root.geometry("560x700")
root.resizable(0,0)

#main menu
firstpage=Frame(root,bg="white")
firstpage.place(width=560,height=700)
img=ImageTk.PhotoImage(Image.open("closed book.jpg"))
label=Label(firstpage,image=img, bg='white')
label.place(x=80,y=50)
labelm=Label(firstpage,text="MATH QUIZ",font=("Chewy", 22),bg='white').place(x=260,y=210)
easy=Button(firstpage,text="EASY",font=("Chewy", 15), bg='pink', fg='black',command=lambda: switch_to_frame(easypage)).place(x=250,y=320)
med=Button(firstpage,text="MEDIUM",font=("Chewy", 15), bg='green', fg='black',command=lambda: switch_to_frame(medpage)).place(x=350,y=320)
hard=Button(firstpage,text="HARD",font=("Chewy", 15), bg='red', fg='black',command=lambda: switch_to_frame(hardpage)).place(x=250,y=380)



#easy mode
easypage=Frame(root, bg='white')
easypage.place(width=560,height=700)
img2=ImageTk.PhotoImage(Image.open("openbook.png"))
label2=Label(easypage,image=img2,bg='white').place(x=-420,y=80)

#questions
question_number={"easy":0,"medium":0,"hard":0}
current_difficulty=""
#easy questions
#i asked chatgpt for suggestions on how to create a sticker look for my text and it suggested using a Canvas and told me how it works, i still wrote the code for it
easyq1=Canvas(easypage,width=200,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            easyq1.create_text(100+x,40+y,text="2 + 2 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            easyq1.create_text(100+x,40+y,text="2 + 2 = ?", font=("Bondar", 40),fill='white')
easyq1.create_text(100,40,text="2 + 2 = ?", font=("Bondar", 40),fill='black')
#easy queastion 2
easyq2=Canvas(easypage,width=200,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            easyq2.create_text(100+x,40+y,text="1 + 9 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            easyq2.create_text(100+x,40+y,text="1 + 9 = ?", font=("Bondar", 40),fill='white')
easyq2.create_text(100,40,text="1 + 9 = ?", font=("Bondar", 40),fill='black')
#easy question 3
easyq3=Canvas(easypage,width=200,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            easyq3.create_text(100+x,40+y,text="5 + 3 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            easyq3.create_text(100+x,40+y,text="5 + 3 = ?", font=("Bondar", 40),fill='white')
easyq3.create_text(100,40,text="5 + 3 = ?", font=("Bondar", 40),fill='black')
#easy queastion 4
easyq4=Canvas(easypage,width=200,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            easyq4.create_text(100+x,40+y,text="8 + 7 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            easyq4.create_text(100+x,40+y,text="8 + 7 = ?", font=("Bondar", 40),fill='white')
easyq4.create_text(100,40,text="8 + 7 = ?", font=("Bondar", 40),fill='black')
#easy queation 5
easyq5=Canvas(easypage,width=200,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            easyq5.create_text(100+x,40+y,text="4 + 9 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            easyq5.create_text(100+x,40+y,text="4 + 9 = ?", font=("Bondar", 40),fill='white')
easyq5.create_text(100,40,text="4 + 9 = ?", font=("Bondar", 40),fill='black')
#easy questions list
easyquestions=[easyq1,easyq2,easyq3,easyq4,easyq5]
#answer box
easyanswer=Entry(easypage,font=("Chewy",25),width=5)
easyanswer.place(x=220,y=300)
#easy answers
easy_answers=[4,10,8,15,13]

#submit button easy
sticky=ImageTk.PhotoImage(Image.open("sticky.png"))
easybutton=Button(easypage,image=sticky,text="SUBMIT",compound='center', font=("Chewy", 20),bg='#faf6f3', fg='black', relief='flat',overrelief='flat',highlightthickness=0,activebackground='#faf6f3',command=lambda:check_answer(easyquestions,"easy",easyanswer,easy_answers)).place(x=200,y=390)
easyq1.place(x=185,y=200)
#enter button submits



#medium page
medpage=Frame(root, bg='white')
medpage.place(width=560,height=700)
imgm=ImageTk.PhotoImage(Image.open("openbook.png"))
labelme=Label(medpage,image=img2,bg='white').place(x=-420,y=80)
#medium qiestions
medq1=Canvas(medpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            medq1.create_text(200+x,40+y,text="17 + 5 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            medq1.create_text(200+x,40+y,text="17 + 5 = ?", font=("Bondar", 40),fill='white')
medq1.create_text(200,40,text="17 + 5 = ?", font=("Bondar", 40),fill='black')
#queastion 2
medq2=Canvas(medpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            medq2.create_text(200+x,40+y,text="11 + 16 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            medq2.create_text(200+x,40+y,text="11 + 16 = ?", font=("Bondar", 40),fill='white')
medq2.create_text(200,40,text="11 + 16 = ?", font=("Bondar", 40),fill='black')
#med question 3
medq3=Canvas(medpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            medq3.create_text(200+x,40+y,text="50 - 18 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            medq3.create_text(200+x,40+y,text="50 - 18 = ?", font=("Bondar", 40),fill='white')
medq3.create_text(200,40,text="50 - 18 = ?", font=("Bondar", 40),fill='black')
#m queastion 4
medq4=Canvas(medpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            medq4.create_text(200+x,40+y,text="80 + 17 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            medq4.create_text(200+x,40+y,text="80 + 17 = ?", font=("Bondar", 40),fill='white')
medq4.create_text(200,40,text="80 + 17 = ?", font=("Bondar", 40),fill='black')
#med queation 5
medq5=Canvas(medpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            medq5.create_text(200+x,40+y,text="14 + 9 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            medq5.create_text(200+x,40+y,text="14 + 9 = ?", font=("Bondar", 40),fill='white')
medq5.create_text(200,40,text="14 + 9 = ?", font=("Bondar", 40),fill='black')
#medium questions list
mediumquestions=[medq1,medq2,medq3,medq4,medq5]
#answer box m
mediumanswer=Entry(medpage,font=("Chewy",25),width=5)
mediumanswer.place(x=220,y=300)
#medium answers
medanswers=[22,27,32,97,23]
medq1.place(x=90,y=200)
medbutton=Button(medpage,image=sticky,text="SUBMIT",compound='center', font=("Chewy", 20),bg='#faf6f3', fg='black', relief='flat',overrelief='flat',highlightthickness=0,activebackground='#faf6f3',command=lambda:check_answer(mediumquestions,"medium",mediumanswer,medanswers)).place(x=200,y=390)


#hard page
hardpage=Frame(root, bg='white')
hardpage.place(width=560,height=700)
imgh=ImageTk.PhotoImage(Image.open("openbook.png"))
labelhd=Label(hardpage,image=img2,bg='white').place(x=-420,y=80)
#hard qiestions
hardq1=Canvas(hardpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            hardq1.create_text(200+x,40+y,text="1701 + 59 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            hardq1.create_text(200+x,40+y,text="1701 + 59 = ?", font=("Bondar", 40),fill='white')
hardq1.create_text(200,40,text="1701 + 59 = ?", font=("Bondar", 40),fill='black')
#queastion 2
hardq2=Canvas(hardpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            hardq2.create_text(200+x,40+y,text="11 + 16 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            hardq2.create_text(200+x,40+y,text="11 + 16 = ?", font=("Bondar", 40),fill='white')
hardq2.create_text(200,40,text="11 + 16 = ?", font=("Bondar", 40),fill='black')
#med question 3
hardq3=Canvas(hardpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            hardq3.create_text(200+x,40+y,text="50 - 18 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            hardq3.create_text(200+x,40+y,text="50 - 18 = ?", font=("Bondar", 40),fill='white')
hardq3.create_text(200,40,text="50 - 18 = ?", font=("Bondar", 40),fill='black')
#m queastion 4
hardq4=Canvas(hardpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            hardq4.create_text(200+x,40+y,text="80 + 17 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            hardq4.create_text(200+x,40+y,text="80 + 17 = ?", font=("Bondar", 40),fill='white')
hardq4.create_text(200,40,text="80 + 17 = ?", font=("Bondar", 40),fill='black')
#med queation 5
hardq5=Canvas(hardpage,width=400,height=100,bg='#faf6f3',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            hardq5.create_text(200+x,40+y,text="4 + 9 = ?", font=("Bondar", 40),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            hardq5.create_text(200+x,40+y,text="4 + 9 = ?", font=("Bondar", 40),fill='white')
hardq5.create_text(200,40,text="4 + 9 = ?", font=("Bondar", 40),fill='black')
#medium questions list
hardquestions=[hardq1,hardq2,hardq3,hardq4,hardq5]
#hard answer box 
hardanswer=Entry(hardpage,font=("Chewy",25),width=5)
hardanswer.place(x=220,y=300)
#hard answers
hardanswers=[1760,27,32,97,13]
hardq1.place(x=90,y=200)
hardbutton=Button(hardpage,image=sticky,text="SUBMIT",compound='center', font=("Chewy", 20),bg='#faf6f3', fg='black', relief='flat',overrelief='flat',highlightthickness=0,activebackground='#faf6f3',command=lambda:check_answer(hardquestions,"hard",hardanswer,hardanswers)).place(x=200,y=390)


#scores
#score pages
#0/5
score0=Frame(root,bg='white')
score0.place(width=560,height=700)
imgs=ImageTk.PhotoImage(Image.open("last page.jpg"))
label3=Label(score0,image=imgs, bg='white')
label3.place(x=30,y=50)
fail=Canvas(score0,width=200,height=100,bg='#f9f1de',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            fail.create_text(100+x,50+y,text="0/5", font=("Bondar", 70),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            fail.create_text(100+x,50+y,text="0/5", font=("Bondar", 70),fill='white')
fail.create_text(100,50,text="0/5", font=("Bondar", 70),fill='black')
fail.place(x=200,y=180)
labelf=Label(score0, text="...yeesh (¬_¬')", font=("Chewy",30), bg='#f9f1de',fg='#614d3d').place(x=200,y=360)


score1=Frame(root,bg='white')
score1.place(width=560,height=700)
label4=Label(score1,image=imgs, bg='white')
label4.place(x=30,y=50)
oof=Canvas(score1,width=200,height=100,bg='#f9f1de',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            oof.create_text(100+x,50+y,text="1/5", font=("Bondar", 70),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            oof.create_text(100+x,50+y,text="1/5", font=("Bondar", 70),fill='white')
oof.create_text(100,50,text="1/5", font=("Bondar", 70),fill='black')
oof.place(x=200,y=180)
labeld=Label(score1, text="you tried (ᵕ•᷄ ᴗ•᷅ )", font=("Chewy",30), bg='#f9f1de',fg='#614d3d').place(x=200,y=360)
#home button



score2=Frame(root,bg='white')
score2.place(width=560,height=700)
label5=Label(score2,image=imgs, bg='white')
label5.place(x=30,y=50)
eh=Canvas(score2,width=200,height=100,bg='#f9f1de',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            eh.create_text(100+x,50+y,text="2/5", font=("Bondar", 70),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            eh.create_text(100+x,50+y,text="2/5", font=("Bondar", 70),fill='white')
eh.create_text(100,50,text="2/5", font=("Bondar", 70),fill='black')
eh.place(x=200,y=180)
labelc=Label(score2, text="it's...fine (•⤙•)", font=("Chewy",30), bg='#f9f1de',fg='#614d3d').place(x=200,y=360)

score3=Frame(root,bg='white')
score3.place(width=560,height=700)
label5=Label(score3,image=imgs, bg='white')
label5.place(x=30,y=50)
imgo=ImageTk.PhotoImage(Image.open("sparkle.png"))
label35=Label(score3,image=imgo, bg='#f9f1de')
label35.place(x=370,y=62)
okay=Canvas(score3,width=200,height=100,bg='#f9f1de',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            okay.create_text(100+x,50+y,text="3/5", font=("Bondar", 70),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            okay.create_text(100+x,50+y,text="3/5", font=("Bondar", 70),fill='white')
okay.create_text(100,50,text="3/5", font=("Bondar", 70),fill='black')
okay.place(x=200,y=180)
labelo=Label(score3, text="Nice try ! (˶ᵔ ᵕ ᵔ˶)", font=("Chewy",30), bg='#f9f1de',fg='#614d3d').place(x=190,y=360)




score4=Frame(root,bg='white')
score4.place(width=560,height=700)
labelg=Label(score4,image=imgs, bg='white')
labelg.place(x=30,y=50)
labelgo=Label(score4,image=imgo, bg='#f9f1de')
labelgo.place(x=370,y=62)
imgood=ImageTk.PhotoImage(Image.open("images.png"))
labelgood=Label(score4,image=imgood, bg='#f9f1de')
labelgood.place(x=140,y=450)
good=Canvas(score4,width=200,height=100,bg='#f9f1de',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            good.create_text(100+x,50+y,text="4/5", font=("Bondar", 70),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            good.create_text(100+x,50+y,text="4/5", font=("Bondar", 70),fill='white')
good.create_text(100,50,text="4/5", font=("Bondar", 70),fill='black')
good.place(x=200,y=180)
label45=Label(score4, text="Good Job! (˶ˆᗜˆ˵)", font=("Chewy",30), bg='#f9f1de',fg='#614d3d').place(x=190,y=360)

score5=Frame(root,bg='white')
score5.place(width=560,height=700)
labelgr=Label(score5,image=imgs, bg='white')
labelgr.place(x=30,y=50)
labelp=Label(score5,image=imgo, bg='#f9f1de')
labelp.place(x=370,y=62)
labelgreat=Label(score5,image=imgood, bg='#f9f1de')
labelgreat.place(x=140,y=450)
great=Canvas(score5,width=200,height=100,bg='#f9f1de',highlightthickness=0)
for x in range(-7,8):
    for y in range(-7,8):
        if x*x + y*y<=49:
            great.create_text(100+x,50+y,text="5/5", font=("Bondar", 70),fill='grey')
for x in range(-6,7):
    for y in range(-6,7):
        if x*x + y*y<=36:
            great.create_text(100+x,50+y,text="5/5", font=("Bondar", 70),fill='white')
great.create_text(100,50,text="5/5", font=("Bondar", 70),fill='black')
great.place(x=200,y=180)
label55=Label(score5, text="(つ｡> ᵕ <)つ♡ Perfect!", font=("Chewy",30), bg='#f9f1de',fg='#614d3d').place(x=150,y=360)


scorepages=[score0,score1,score2,score3,score4,score5]
#score counter
scores={"easy":0,"medium":0,"hard":0}

for page in scorepages:
    Button(page,text="Try again?",font=("Chewy",15),bg='#1c8dd1',fg='white',command=try_again).place(x=260,y=460)

#warning popup for text
warning=Label(root,text="Please Enter a Digit!",font=("Chewy",15),bg='#faf6f3', fg='#614d3d')

#quit button
bookmark=ImageTk.PhotoImage(Image.open("tab.png"))
quit1=Button(easypage,image=bookmark,text="Quit",font=("Chewy", 15),bg='#faf6f3',fg='white',compound='center',command=lambda:quit_quiz(easyquestions,"easy",easyanswer)).place(x=12,y=110) 

firstpage.tkraise()
root.bind("<Return>",enter_submit)
root.mainloop()
