from tkinter import*
import tkinter as tk
from tkinter import messagebox 
from PIL import Image,ImageTk
from time import strftime
from tkinter import ttk
from tkcalendar import Calendar, DateEntry

top=Tk()
top.geometry('1800x1536')
top.title('Booking')



def front():
    top.destroy()
    import front


def registration():
    top.destroy()
    import registration 

def records():
    top.destroy()
    import records     

def aboutus():
    top.destroy()
    import aboutus 

def time():
    string=strftime("%a, %h %d %Y")
    l77.config(text=string)
    l77.after(1000,time)   

def show():
    s = cal.get()
    print(s)



image_path = r'C:\Users\nc441\OneDrive\Pictures\4b07136e303947c2f2075b5b1995cf20.png' 
logo = Image.open(image_path) 
logo = logo.resize((130, 130)) # Resize the image if needed 
logo =ImageTk.PhotoImage(logo)   


f1=Frame(top,height=150,width=1536,bg='white',bd=8,relief ='groove')
f1.place(x=0,y=0)

f2=Frame(top,height=45,width=2000,bg='white',bd=4,relief ='groove')
f2.place(x=0,y=150)


f3=Frame(top,height=100,width=1536,bg='light blue')
f3.place(x=0,y=196)


f4=LabelFrame(top,text='Bookibg Details',height=580,width=500,bg='white',font='Arial 15 bold')
f4.place(x=0,y=296)

l=Label(f1,text='HOTEL MANAGEMENT SYSTEM',fg='black',bg='white',font='Arial 40 bold')
l.place(x=400,y=40)

l2=Label(f3,text='ROOM BOOKING DETAILS',fg='black',bg='light blue',font='Arial 30 bold')
l2.place(x=550,y=30)


logo_label1 = tk.Label(f1, image=logo) 
logo_label1.image = logo
logo_label1.place(x=2, y=0) # Position the first logo in the top-left corner 

logo_label2 = tk.Label(f1, image=logo) 
logo_label2.image = logo
logo_label2.place(x=1385,y=0)


l3=Label(f4,text='Customer contact :-',fg='black',bg='white',font=('Arial 13 '))
l3.place(x=10,y=15)

e3=Entry(f4,fg='black',font=('Arial 15'))
e3.place(x=165,y=15)

l4=Label(f4,text='Check_in Date :-',fg='black',bg='white',font=('Arial 13'))
l4.place(x=10,y=55)


cal = DateEntry(f4, weidth=55, bg="dark blue", fg="white")
cal.place(x=165,y=45)


l5=Label(f4,text='Check_out Date :-',fg='black',bg='white',font=('Arial 13'))
l5.place(x=10,y=95)

cal1 = DateEntry(f4, weidth=55, bg="dark blue", fg="white")
cal1.place(x=165,y=95)


l77=Label(top,bg='WHITE',fg='Black',font=('arial 17 bold'))
l77.place(x=1310,y=155)
time()


b1 = Button(top,bg='white', text='REGISTRATION', font=("arial 15 bold"),command=registration)
b1.place(x=0, y=150)

b2 = Button(top,bg='white', text='BOOKINGS', font=("arial 15 bold"))
b2.place(x=167, y=150)

b3 = Button(top,bg='white', text='RECORDS', font=("arial 15 bold"),command=records)
b3.place(x=294, y=150)

b4 = Button(top,bg='white', text='ABOUT US', font=("arial 15 bold"),command=aboutus)
b4.place(x=411, y=150)

b5 = Button(top,bg='white', text='EXIT', font=("arial 15 bold"),command=exit)
b5.place(x=532, y=150)

b5 = Button(f4,bg='black',fg='white' ,text='FATCH ALL', font=("arial 10 bold"))#,command=exit)
b5.place(x=400, y=15)

top.mainloop()