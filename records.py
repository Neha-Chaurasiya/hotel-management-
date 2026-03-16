from tkinter import*
import tkinter as tk
from tkinter import messagebox 
from PIL import Image,ImageTk
from time import strftime
from tkinter import ttk

top=Tk()
top.geometry('1800x1536')
top.title('Booking')



def front():
    top.destroy()
    import front


def registration():
    top.destroy()
    import registration 

def booking():
    top.destroy()
    import booking    

def aboutus():
    top.destroy()
    import aboutus 

def time():
    string=strftime("%a, %h %d %Y")
    l77.config(text=string)
    l77.after(1000,time)   

def insert():
    k = e1.get()
    k2 = e2.get()
    k3 = cb.get()
    
   
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='12345', db='project')
    cur = db.cursor()
    s = "insert into room_records values('%s','%s','%s')" % (k, k2, k3)
    result = cur.execute(s)
    if (result > 0):
        messagebox.showinfo("Result", "Record inserted successfully")
    else:
        messagebox.showinfo("Result", "Record not inserted")
    db.commit()

    e1.delete(0,"end")
    e2.delete(0, "end")


def update():
    try:
        k = e1.get()
        k2 = e2.get()
        k3 = cb.get()
        
        import pymysql as sql
        db = sql.connect(host='localhost', user='root', password='12345', db='project')
        cur = db.cursor()
        s = "UPDATE room_records SET floor=%s, room_no=%s, room_type=%s"
        t = (k2, k3, k)

        result = cur.execute(s, t)
        db.commit()

        if result > 0:
            messagebox.showinfo("Result", "Record updated successfully")
        else:
            messagebox.showinfo("Result", "Record not updated")

    finally:
        db.close()


def delete():
    pass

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


f4=LabelFrame(top,text='New Room Add',height=350,width=700,bg='white',font='Arial 15')
f4.place(x=0,y=296)


f5=LabelFrame(top,text='Room Records',height=590,width=836,bg='white',font='Arial 15')
f5.place(x=700,y=296)

tv = ttk.Treeview(f5)
tv['columns'] = ('Floor No','Room No', 'Room Type')
tv.column('#0', width=0, stretch=YES)
tv.column('Floor No', anchor=CENTER, width=266)
tv.column('Room No', anchor=CENTER, width=266)
tv.column('Room Type', anchor=CENTER, width=266)

tv.heading('Floor No', text='Floor No', anchor=CENTER)
tv.heading('Room No', text='Room No', anchor=CENTER)
tv.heading('Room Type', text='Room Type', anchor=CENTER)
tv.place(x=10, y=10)


l=Label(f1,text='HOTEL MANAGEMENT SYSTEM',fg='black',bg='white',font='Arial 40 bold')
l.place(x=400,y=40)

l2=Label(f3,text='ROOM RECORD DETAILS',fg='black',bg='light blue',font='Arial 30 bold')
l2.place(x=550,y=30)


logo_label1 = tk.Label(f1, image=logo) 
logo_label1.image = logo
logo_label1.place(x=2, y=0) # Position the first logo in the top-left corner 

logo_label2 = tk.Label(f1, image=logo) 
logo_label2.image = logo
logo_label2.place(x=1385,y=0)


l77=Label(top,bg='WHITE',fg='Black',font=('arial 17 bold'))
l77.place(x=1310,y=155)
time()

l3=Label(f4,text='Floor :-',fg='black',bg='white',font=('Arial 13'))
l3.place(x=10,y=50)

e1=Entry(f4,fg='black',font=('Arial 20'))
e1.place(x=150,y=50)

l4=Label(f4,text='Room No :-',fg='black',bg='white',font=('Arial 13'))
l4.place(x=10,y=90)

e2=Entry(f4,fg='black',font=('Arial 20'))
e2.place(x=150,y=90)

l5=Label(f4,text='Room Type :-',fg='black',bg='white',font=('Arial 13'))
l5.place(x=10,y=130)

n2 = ['Select', 'Single','double']
cb = ttk.Combobox(f4, value=n2, font='Arial 15')
cb.place(x=150, y=130)
cb.current(0)

b1 = Button(top,bg='white', text='REGISTRATION', font=("arial 15 bold"),command=registration)
b1.place(x=0, y=150)

b2 = Button(top,bg='white', text='BOOKINGS', font=("arial 15 bold"),command=booking)
b2.place(x=167, y=150)

b3 = Button(top,bg='white', text='RECORDS', font=("arial 15 bold"))
b3.place(x=294, y=150)

b4 = Button(top,bg='white', text='ABOUT US', font=("arial 15 bold"),command=aboutus)
b4.place(x=411, y=150)

b5 = Button(top,bg='white', text='EXIT', font=("arial 15 bold"),command=exit)
b5.place(x=532, y=150)

b6 = Button(f4,bg='gray', text='ADD', font=("arial 15 bold"),command=insert)
b6.place(x=150, y=190)

b7 = Button(f4,bg='gray', text='UPDATE', font=("arial 15 bold"),command=update)
b7.place(x=210, y=190)

b8 = Button(f4,bg='gray', text='DELETE', font=("arial 15 bold"),command=delete)
b8.place(x=310, y=190)

top.mainloop()