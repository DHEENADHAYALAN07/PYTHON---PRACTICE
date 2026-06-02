from tkinter import *
from tkinter import ttk

ob= Tk()
ob.title("SHOPPING")
ob.geometry('400x350')
ob.config(bg="pink")

def getvalues(selected):#shampoo
    dm1.set_menu(*option1.get(selected))
    print(dropvar.get())

def getvalues1(selected):#h&s
    dm2.set_menu(*option2.get(selected))
    print(dropvar1.get())

Label(ob,text="Department",bg="pink",font=("calibri",12)).place(x=45,y=103)
Label(ob,text="Brand",bg="pink",font=("calibri",12)).place(x=45,y=153)
Label(ob,text="Price Range",bg="pink",font=("calibri",12)).place(x=45,y=203)

dropvar=StringVar()
dropvar1=StringVar()
dropvar2=StringVar()

option=['Shampoo','Soap','Hair Oil']

option1={
    'Shampoo':[" ",'Head&Shoulders','Himalaya'],
    'Soap':[" ",'Cinthol','Hamam'],
    'Hair Oil' :["",'Parachute','Indulekha'],
}

option2={
    'Head&Shoulders':["",'Rs.5','Rs.67','Rs.125'],
    'Himalaya':["",'Rs.65','Rs.135'],
    'Cinthol':["",'Rs.10','Rs.56','Rs.145'],
    'Hamam':["",'Rs.10','Rs.46','Rs.115'],
    'Parachute':[" ",'Rs.10','Rs.56','Rs.145'],
    'Indulekha':["",'Rs.56','Rs.125'],  
}

dm=ttk.OptionMenu(ob,dropvar,'---Daily Usage---',*option,command = getvalues)
dm.place(x=145,y=103)

dm1=ttk.OptionMenu(ob,dropvar1,'---select---',*option1,command = getvalues1)
dm1.place(x=145,y=153)

dm2=ttk.OptionMenu(ob,dropvar2,'---select---')
dm2.place(x=145,y=203)

ob.mainloop()
