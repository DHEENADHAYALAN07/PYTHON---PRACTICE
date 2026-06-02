from tkinter import *
import tkinter.messagebox

root=Tk()

name=StringVar()
passw=StringVar()
cpassw=StringVar()

def register():
    if passw.get()==cpassw.get():
        with open("log.txt",'a') as f:
            f.write(f'{name.get()},{passw.get()}')
            tkinter.messagebox.showinfo('Register',"SUCCESSFULLY REGISTERD")       
    else:
        tkinter.messagebox.showinfo('Register',("PASSWORDS ARE NOT MATCHED"))
               
Label(text="Name").grid(row=0,column=0)
Label(text="Password").grid(row=1,column=0)
Label(text="Confirm Password").grid(row=2,column=0)

Entry(root,textvariable=name).grid(row=0,column=1)
Entry(root,textvariable=passw).grid(row=1,column=1)
Entry(root,show="*",textvariable=cpassw).grid(row=2,column=1)

Button(root,text="Submit",command=register).grid(row=3,column=1)

root.title("Registration")
root.geometry("300x200")
root.mainloop()


