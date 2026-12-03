
from tkinter import *
from tkinter import simpledialog, messagebox
from tkinter.scrolledtext import ScrolledText

#load student records
students=[]

def load_students():
    students.clear()
    try:
        with open("studentMarks.txt","r") as file:
            lines=file.readlines()

        for line in lines[1:]:
            data=line.strip().split(",")
            if len(data)==6:
                students.append([data[0],data[1],int(data[2]),int(data[3]),int(data[4]),int(data[5])])

    except FileNotFoundError:
        messagebox.showerror("Error","studentMarks.txt was not found!")

#save student records
def save_students():
    with open("studentMarks.txt","w") as file:
        file.write(str(len(students))+"\n")
        for student in students:
            file.write(",".join(str(item) for item in student)+"\n")

#calculate percentage
def percentage(student):
    total=student[2]+student[3]+student[4]+student[5]
    return total/160*100

#calculate grade
def grade(student):
    mark=percentage(student)
    if mark>=70:
        return "A"
    elif mark>=60:
        return "B"
    elif mark>=50:
        return "C"
    elif mark>=40:
        return "D"
    else:
        return "F"

#display one record
def display_student(student):
    coursework=student[2]+student[3]+student[4]

    output.insert(END,"Name: "+student[1]+"\n")
    output.insert(END,"Student Number: "+student[0]+"\n")
    output.insert(END,"Coursework: "+str(coursework)+"/60\n")
    output.insert(END,"Exam: "+str(student[5])+"/100\n")
    output.insert(END,"Percentage: "+str(round(percentage(student),2))+"%\n")
    output.insert(END,"Grade: "+grade(student)+"\n\n")

#view all students
def view_all():
    output.delete("1.0",END)

    for student in students:
        display_student(student)

    if students:
        average=sum(percentage(student) for student in students)/len(students)
        output.insert(END,"Number of students: "+str(len(students))+"\n")
        output.insert(END,"Class average: "+str(round(average,2))+"%")

#find student
def find_student():
    search=simpledialog.askstring("Find Student","Enter student name or number:")

    if search is None:
        return None

    for student in students:
        if search.strip().lower()==student[0].lower() or search.strip().lower()==student[1].lower():
            return student

    messagebox.showwarning("Not Found","Student not found!")
    return None

#view individual record
def view_individual():
    student=find_student()
    if student:
        output.delete("1.0",END)
        display_student(student)

#highest score
def highest_score():
    if students:
        student=max(students,key=percentage)
        output.delete("1.0",END)
        display_student(student)

#lowest score
def lowest_score():
    if students:
        student=min(students,key=percentage)
        output.delete("1.0",END)
        display_student(student)

#sort records
def sort_students():
    if not students:
        return

    ascending=messagebox.askyesno("Sort Records","Sort in ascending order?\nYes = Ascending\nNo = Descending")

    students.sort(key=percentage,reverse=not ascending)
    view_all()

#ask for student information
def student_details():
    code=simpledialog.askstring("Student Number","Enter a 4-digit student number:")
    if code is None:
        return None

    if not code.isdigit() or len(code)!=4 or code=="0000":
        messagebox.showwarning("Invalid","Student number must be between 1000 and 9999!")
        return None

    name=simpledialog.askstring("Student Name","Enter student name:")
    if name is None:
        return None

    if not name.strip() or "," in name:
        messagebox.showwarning("Invalid","Please enter a valid name!")
        return None

    marks=[]
    for i in range(1,5):
        if i==4:
            maximum=100
            title="Exam Mark"
        else:
            maximum=20
            title="Coursework "+str(i)

        mark=simpledialog.askinteger(title,"Enter mark (0-"+str(maximum)+"):",minvalue=0,maxvalue=maximum)
        if mark is None:
            return None

        marks.append(mark)

    return [code,name.strip(),marks[0],marks[1],marks[2],marks[3]]

#add student
def add_student():
    student=student_details()
    if student is None:
        return

    for existing in students:
        if existing[0]==student[0]:
            messagebox.showwarning("Error","That student number already exists!")
            return

    students.append(student)
    save_students()
    view_all()
    messagebox.showinfo("Success","Student added!")

#delete student
def delete_student():
    student=find_student()
    if student is None:
        return

    if messagebox.askyesno("Delete","Delete "+student[1]+"?"):
        students.remove(student)
        save_students()
        view_all()

#update student
def update_student():
    student=find_student()
    if student is None:
        return

    new_data=student_details()
    if new_data is None:
        return

    for existing in students:
        if existing!=student and existing[0]==new_data[0]:
            messagebox.showwarning("Error","That student number already exists!")
            return

    student[:]=new_data
    save_students()
    view_all()
    messagebox.showinfo("Success","Student updated!")

#window
root=Tk()
root.title("Student Manager")
root.geometry("650x650")
root.resizable(0,0)

Label(root,text="STUDENT MANAGER",font=("Arial",22)).place(x=185,y=20)

#menu buttons
Button(root,text="View All Students",width=23,command=view_all).place(x=70,y=90)
Button(root,text="View Individual Student",width=23,command=view_individual).place(x=350,y=90)

Button(root,text="Highest Score",width=23,command=highest_score).place(x=70,y=140)
Button(root,text="Lowest Score",width=23,command=lowest_score).place(x=350,y=140)

Button(root,text="Sort Records",width=23,command=sort_students).place(x=70,y=190)
Button(root,text="Add Student",width=23,command=add_student).place(x=350,y=190)

Button(root,text="Delete Student",width=23,command=delete_student).place(x=70,y=240)
Button(root,text="Update Student",width=23,command=update_student).place(x=350,y=240)

#results
output=ScrolledText(root,width=70,height=17,font=("Arial",11))
output.place(x=35,y=310)

load_students()

root.mainloop()
