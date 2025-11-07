import tkinter
from tkinter import *
from tkinter import messagebox

import pages.admin as admin

def login_user():
    name = StringVar()
    password = IntVar()

    def login_true(name, password):
        naam = name.get()
        ps = password.get()
        if naam == 'admin' and ps == '0000':
            window_login.destroy()
            admin.admin_w()
        else:
            messagebox.showinfo("message", "Your username or password is incorrect")

    window_login = tkinter.Tk()
    window_login.title('Login Window')
    window_login.geometry('270x180')
    window_login.resizable(False, False)

    username = Label(window_login, text="Username: ")
    username.pack()
    entry_username = Entry(window_login, textvariable=name)
    entry_username.pack()

    password = Label(window_login, text='Password: ')
    password.pack()
    entry_password = Entry(window_login, textvariable= password)
    entry_password.pack()

    bt_login = Button(window_login, text='Log In',padx=10, pady=4, command=lambda:login_true(entry_username, entry_password))
    bt_login.pack(pady= 20)

    window_login.mainloop()