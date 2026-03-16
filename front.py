from tkinter import*
from tkinter import messagebox
import tkinter as tk 
from PIL import Image,ImageTk
from time import strftime

top=Tk()
top.geometry('1900x1536')
top.title('Hotel Management System')



def registration():
    top.destroy()
    import registration


def booking():
    top.destroy()
    import booking  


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

path=r"C:\Users\nc441\OneDrive\Pictures\5553455152b630535349aa9724e0feca (1).jpg"
img = ImageTk.PhotoImage(Image.open(path))


path=r"C:\Users\nc441\Downloads\hotelpool.jpeg"
imgg = ImageTk.PhotoImage(Image.open(path))


image_path = r'C:\Users\nc441\OneDrive\Pictures\4b07136e303947c2f2075b5b1995cf20.png' 
logo = Image.open(image_path) 
logo = logo.resize((130, 130)) # Resize the image if needed 
logo =ImageTk.PhotoImage(logo)

f1=Frame(top,height=150,width=1536,bg='white',bd=8,relief ='groove')
f1.place(x=0,y=0)

f2=Frame(top,height=40,width=1536,bg='white',bd=2,relief ='groove')
f2.place(x=0,y=150)

f3=Frame(top,height=700,width=2000,bg='white',bd=4,relief ='groove')
f3.place(x=0,y=190)

f4=Frame(top,height=700,width=340,bg='white',bd=3,relief ='groove')
f4.place(x=1183,y=190)


l=Label(f1,text='HOTEL MANAGEMENT SYSTEM',fg='black',bg='white',font='Arial 40 bold')
l.place(x=400,y=40)

l2 = Label(f3, image=img)
l2.pack()
l2.image =img


l3 = Label(f4, image=imgg)
l3.pack()
l3.image =imgg

logo_label1 = tk.Label(f1, image=logo) 
logo_label1.image = logo
logo_label1.place(x=2, y=0) # Position the first logo in the top-left corner 

logo_label2 = tk.Label(f1, image=logo) 
logo_label2.image = logo
logo_label2.place(x=1385,y=0)

l77=Label(top,bg='WHITE',fg='Black',font=('arial 17 bold'))
l77.place(x=1310,y=155)
time()


b1 = Button(top,bg='white', text='REGISTRATION', font=("arial 15 bold"),command=registration)
b1.place(x=0, y=150)

b2 = Button(top,bg='white', text='BOOKINGS', font=("arial 15 bold"),command=booking)
b2.place(x=167, y=150)

b3 = Button(top,bg='white', text='RECORDS', font=("arial 15 bold"),command=records)
b3.place(x=294, y=150)

b4 = Button(top,bg='white', text='ABOUT US', font=("arial 15 bold"),command=aboutus)
b4.place(x=411, y=150)

b5 = Button(top,bg='white', text='EXIT', font=("arial 15 bold"),command=exit)
b5.place(x=532, y=150)

top.mainloop()