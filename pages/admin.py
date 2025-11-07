import tkinter
from tkinter import *
from tkinter import messagebox

def admin_w():
    window_admin = tkinter.Tk()

    window_admin.title("Admin")
    window_admin.geometry("900x500")
    window_admin.resizable(False, False)
    window_admin.config(bg = 'light blue')

    def add_q():
        try:
            note_2.destroy()
            txt.destroy()
            save_bt.destroy()

        except:
            NameError()


        def add_question(n):
            ques_1 = StringVar()
            op_1 = StringVar()
            op_2 = StringVar()
            op_3 = StringVar()
            op_4 = StringVar()
            ans_w = StringVar()

            def next_q(a, b, c, d, e, f):
                a = a.get()
                b = b.get()
                c = c.get()
                d = d.get()
                e = e.get()
                f = f.get()
                text_file = open("resources/questionlist.txt", "a")
                # q = f"[{a}], [{b}], [{c}], [{d}], [{e}], [{f}] |-|\n"
                q = f"{a} |-| {b} |-| {c} |-| {d} |-| {e} |-| {f}\n"
                text_file.write(q)

                add_question(n + 1)

            def done_q(a, b, c, d, e, f):
                a = a.get()
                b = b.get()
                c = c.get()
                d = d.get()
                e = e.get()
                f = f.get()
                text_file = open("resources/questionlist.txt", "a")
                q = f"{a} |-| {b} |-| {c} |-| {d} |-| {e} |-| {f}\n"
                text_file.write(q)

                messagebox.showinfo("message", f"No. of questions added are {n}")

                window_admin.destroy()
                admin_w()

                # done_l = Label(window_admin, text= f"No. of questions added are : {no}")
                # done_l.place(x = 500, y = 200)


            global ques1
            ques1 = Label(
                window_admin,
                text=f'Question {n}:'
            )
            ques1.place(x = 70, y = 130)

            global ques1_ent
            ques1_ent = Entry(
                window_admin, 
                textvariable=ques_1,
                width= 120
            )
            ques1_ent.place(x = 70, y = 150)

            global op1
            global op2
            global op3
            global op4
            global ans

            op1 = Label(window_admin, text='Option 1:  a)')
            op1.place(x = 80, y = 190)
            op2 = Label(window_admin, text='Option 2:  b)')
            op2.place(x = 80, y = 220)
            op3 = Label(window_admin, text='Option 3:  c)')
            op3.place(x = 80, y = 250)
            op4 = Label(window_admin, text='Option 4:  d)')
            op4.place(x = 80, y = 280)
            ans = Label(window_admin, text='Answer: ')
            ans.place(x = 80, y = 320)

            global op1_ent
            global op2_ent
            global op3_ent
            global op4_ent
            global ans_ent

            op1_ent = Entry(window_admin, textvariable= op_1)
            op1_ent.place(x = 220, y = 190)
            op2_ent = Entry(window_admin, textvariable= op_2)
            op2_ent.place(x = 220, y = 220)
            op3_ent = Entry(window_admin, textvariable= op_3)
            op3_ent.place(x = 220, y = 250)
            op4_ent = Entry(window_admin, textvariable= op_4)
            op4_ent.place(x = 220, y = 280)
            ans_ent = Entry(window_admin, textvariable=ans_w)
            ans_ent.place(x = 220, y = 320)

            global nxt
            nxt = Button(window_admin, text='Next', width=19, command=lambda:next_q(ques1_ent, op1_ent, op2_ent, op3_ent, op4_ent, ans_ent))
            nxt.place(x = 500, y = 400)

            global done
            done = Button(window_admin, text="Done", width=19, command=lambda:done_q(ques1_ent, op1_ent, op2_ent, op3_ent, op4_ent, ans_ent))
            done.place(x = 660, y = 400)
 
        
        global note
        note = Label(
            window_admin,
            text="*Note:- Just enter the question, its options and answer and, for the next questions click next and add the questions\n When all the questions are added click done",
            font=('Comic Sans MS', '10')
        )
        note.place(x = 70, y = 70)

        add_question(1)


    def del_q():
        messagebox.askokcancel("Warning!!", "This will delete all the questions")
        fl = open("resources/questionlist.txt", 'w')
        fl.write('')
        fl.close()


    def edit_q():
        try:
            note.destroy()
            ques1.destroy()
            ques1_ent.destroy()
            op1.destroy()
            op2.destroy()
            op3.destroy()
            op4.destroy()
            ans.destroy()
            op1_ent.destroy()
            op2_ent.destroy()
            op3_ent.destroy()
            op4_ent.destroy()
            ans_ent.destroy()
            nxt.destroy()
            done.destroy()

        except:
            NameError()

        global note_2
        note_2 = Label(
            window_admin,
            text='''IMPORTANT INSTRUCTIONS:-
                  1. Each line contains a question with there options and answer
                  2. The questions are in the format:-
                     question |-| option1 |-| option2 |-| option3 |-| option4 |-| answer
                  3. To edit a question, just change the question, options or the answer and then save it in this format''',
            justify= 'left',
            relief='raised',
            pady = 10,
            padx = 8
        )
        note_2.place(x = 90, y =280) 

        def save_text():
            text_file_edit = open("resources/questionlist.txt", 'w')
            text_file_edit.write(txt.get(1.0, END))

            messagebox.showinfo("Message", "Changes saved")

        global txt
        txt = Text(
            window_admin,
            height=12,
            width=90
            )
        txt.place(x = 90, y=60)

        text_file_edit = open("resources/questionlist.txt", 'r')
        t = text_file_edit.read()

        txt.insert(END, t)
        text_file_edit.close()

        global save_bt
        save_bt = Button(window_admin, text='Save', width=19, command=save_text)
        save_bt.place(x = 660, y = 400)


    bt1 = Button(window_admin, text="Add", width= 8, command=add_q)
    bt2 = Button(window_admin, text="Delete", width= 8, command= del_q)
    bt3 = Button(window_admin, text="Edit", width= 8, command=edit_q)

    bt1.place(x=30, y=10)
    bt2.place(x=100, y=10)
    bt3.place(x=170, y=10)

    window_admin.mainloop()
