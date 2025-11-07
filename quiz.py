import tkinter
from tkinter import *
from tkinter import messagebox
import pages.login as login, pages.student as student
root = tkinter.Tk()

root.title("Quiz")
root.geometry("480x530")
root.resizable(True, True)

img_icon = PhotoImage(file = "Icons/quiz_icon.png")
icon = Label(
    root,
    image = img_icon
)
icon.pack()

text = Label(
    root, 
    text="WHO ARE YOU?",
    font= ("Agency FB", 24, "bold")
)
text.pack()

bt_admin = Button(
    root,
    text='Admin',
    activebackground= "light green",
    bd=6,
    pady= 4,
    width=24,
    command=login.login_user
)
bt_admin.pack()

bt_student = Button(
    root,
    text='Student',
    activebackground= "light green",
    bd = 6,
    pady= 4,
    width=24,
    command=student.student_w
)
bt_student.pack()

text1 = Label(
    root, 
    text = "If you want to edit questions click \"Admin\" \n if you want to solve the questions click \'student\'",
    font = ("Chiller", 14, 'bold'),
    pady = 40
)
text1.pack()


root.mainloop()