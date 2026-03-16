from tkinter import*
import tkinter as tk
from tkinter import messagebox 
from PIL import Image,ImageTk
from time import strftime
from tkinter import ttk

top=Tk()
top.geometry('1800x1536')
top.title('Registration')


def front():
    top.destroy()
    import front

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

def insert():
    k = e3.get()
    k2 = e4.get()
    k3 = e5.get()
    k4 = cb.get()
    k5 = int(e7.get())
    k6 = e8.get()
    k7 = cb2.get()
    k8 = cb3.get()
    k9 = e11.get()
    k10 = e12.get()

    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='12345', db='project')
    cur = db.cursor()
    s = "insert into customer values('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')" % (k, k2, k3, k4, k5,k6,k7,k8,k9,k10)
    result = cur.execute(s)
    if (result > 0):
        messagebox.showinfo("result","Record is successfully insert")
    else:
        messagebox.showinfo('result', "Record not inserted")
    db.commit()

    e3.delete(0, "end")
    e4.delete(0,"end")
    e5.delete(0,"end")
    e7.delete(0,"end")
    e8.delete(0,"end")
    e11.delete(0,"end")
    e12.delete(0,"end")

def update():
    k = e3.get()
    k2 = e4.get()
    k3 = e5.get()
    k4 = cb.get()
    k5 = e7.get()  # Get the input as a string
    k6 = e8.get()
    k7 = cb2.get()
    k8 = cb3.get()
    k9 = e11.get()
    k10 = e12.get()

    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='12345', db='project')
    cur = db.cursor()
    s = "UPDATE customer SET customer_name=%s, mother_name=%s, gender=%s, mobile_no=%s, email_id=%s, nationality=%s, id_proof_type=%s, id_number=%s, address=%s WHERE customer_ref = %s"
    t = (k2, k3, k4, k5, k6, k7, k8, k9, k10, k)

    result = cur.execute(s, t)
    db.commit()

    if result > 0:
        messagebox.showinfo("Result", "Record updated successfully")
    else:
        messagebox.showinfo("Result", "Record not updated")



def update():
    k = e3.get()
    k2 = e4.get()
    k3 = e5.get()
    k4 = cb.get()
    k5 = e7.get()  # Get the input as a string
    k6 = e8.get()
    k7 = cb2.get()
    k8 = cb3.get()
    k9 = e11.get()
    k10 = e12.get()

    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='12345', db='project')
    cur = db.cursor()
    s = "UPDATE customer SET customer_name=%s, mother_name=%s, gender=%s, mobile_no=%s, email_id=%s, nationality=%s, id_proof_type=%s, id_number=%s, address=%s WHERE customer_ref = %s"
    t = (k2, k3, k4, k5, k6, k7, k8, k9, k10, k)

    result = cur.execute(s, t)
    db.commit()

    if result > 0:
        messagebox.showinfo("Result", "Record updated successfully")
    else:
        messagebox.showinfo("Result", "Record not updated")




def delete():
    k = e3.get()
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='12345', db='project')
    cur = db.cursor()
    s = "delete from customer where customer_ref=%s"
    result = cur.execute(s, k)
    if (result > 0):
        messagebox.showinfo("Result", "Record deleted successfully")
    else:
        messagebox.showinfo("Result", "Record not deleted")
    db.commit()


def show():
    for i in tv.get_children():
        tv.delete(i)
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='12345', db='project')
    cur = db.cursor()
    s="select*from customer"
    v= cur.execute(s)
    result=cur.fetchall()
    if(v > 0):
        for col in result:
            customer_ref=col[0]
            customer_name = col[1]
            mother_name = col[2]
            gender = col[3]
            mobile_no = col[4]
            email_id = col[5]
            nationality=col[6]
            id_proof_type=col[7]
            id_number=col[8]
            address=col[9]
            tv.insert("",'end',values=(customer_ref,customer_name,mother_name,gender,email_id,mobile_no,nationality,id_proof_type,id_number,address))
            
        else:
            messagebox.showinfo("Result","Record is found")


image_path = r'C:\Users\nc441\OneDrive\Pictures\4b07136e303947c2f2075b5b1995cf20.png' 
logo = Image.open(image_path) 
logo = logo.resize((130, 130)) # Resize the image if needed 
logo =ImageTk.PhotoImage(logo)

f1=Frame(top,height=150,width=1536, bd=8,relief='groove',bg='white')
f1.place(x=0,y=0)

f2=Frame(top,height=47,width=1536,bg='white',bd=3,relief='groove')
f2.place(x=0,y=149)

f3=Frame(top,height=100,width=1536,bg='light blue')
f3.place(x=0,y=196)


f4=LabelFrame(top,text='Customer Details',height=580,width=500,bg='white',font='Arial 15 bold')
f4.place(x=0,y=296)


f5=LabelFrame(top,text='Search System',height=580,width=1036,bg='white',font='Arial 15 bold')
f5.place(x=500,y=296)



tv = ttk.Treeview(f5)
tv['columns'] = ('Customer Ref','Customer Name', 'Mother Name', 'Gender','Mobile No', 'Email ID','Nationality','Id Proof','Id Number','Address')
tv.column('#0', width=0, stretch=NO)
tv.column('Customer Ref', anchor=CENTER, width=50)
tv.column('Customer Name', anchor=CENTER, width=125)
tv.column('Mother Name', anchor=CENTER, width=125)
tv.column('Gender', anchor=CENTER, width=100)
tv.column('Mobile No', anchor=CENTER, width=100)
tv.column('Email ID', anchor=CENTER, width=100)
tv.column('Nationality', anchor=CENTER, width=100)
tv.column('Id Proof', anchor=CENTER, width=100)
tv.column('Id Number', anchor=CENTER, width=100)
tv.column('Address', anchor=CENTER, width=100)

tv.heading('Customer Ref', text='Customer Ref', anchor=CENTER)
tv.heading('Customer Name', text='Customer Name', anchor=CENTER)
tv.heading('Mother Name', text='Mother Name', anchor=CENTER)
tv.heading('Gender', text='Gender', anchor=CENTER)
tv.heading('Mobile No', text='Mobile No', anchor=CENTER)
tv.heading('Email ID', text='Email ID', anchor=CENTER)
tv.heading('Nationality', text='Nationality', anchor=CENTER)
tv.heading('Id Proof', text='Id Proof', anchor=CENTER)
tv.heading('Id Number', text='Id Number', anchor=CENTER)
tv.heading('Address', text='Address', anchor=CENTER)
tv.place(x=10, y=100)


l=Label(f1,text='HOTEL MANAGEMENT SYSTEM',fg='black',bg='white',font='Arial 40 bold')
l.place(x=400,y=50)

l2=Label(f3,text='ADD CUSTOMERS DETAILS',fg='black',bg='light blue',font='Arial 30 bold')
l2.place(x=500,y=30)


logo_label1 = tk.Label(f1, image=logo) 
logo_label1.image = logo
logo_label1.place(x=2, y=0) # Position the first logo in the top-left corner 

logo_label2 = tk.Label(f1, image=logo) 
logo_label2.image = logo
logo_label2.place(x=1385,y=0)



l3=Label(f4,text='Customer Ref :-',fg='black',bg='white',font=('Arial 13 '))
l3.place(x=10,y=10)

e3=Entry(f4,fg='black',font=('Arial 20'))
e3.place(x=150,y=10)

l4=Label(f4,text='Customer Name :-',fg='black',bg='white',font=('Arial 13'))
l4.place(x=10,y=50)

e4=Entry(f4,fg='black',font=('Arial 20'))
e4.place(x=150,y=50)

l5=Label(f4,text=' Mother Name :-',fg='black',bg='white',font=('Arial 13'))
l5.place(x=10,y=90)

e5=Entry(f4,fg='black',font=('Arial 20'))
e5.place(x=150,y=90)

l6=Label(f4,text='Gender :-',fg='black',bg='white',font=('Arial 13'))
l6.place(x=10,y=130)

n1 = ['Select', 'Male','Female', 'Other']
cb = ttk.Combobox(f4, value=n1, font='Arial 15')
cb.place(x=150, y=130)
cb.current(0)

l7=Label(f4,text='Mobile No :-',fg='black',bg='white',font=('Arial 13'))
l7.place(x=10,y=170)

e7=Entry(f4,fg='black',font=('Arial 20'))
e7.place(x=150,y=170)

l8=Label(f4,text='Email Id :-',fg='black',bg='white',font=('Arial 13'))
l8.place(x=10,y=210)

e8=Entry(f4,fg='black',font=('Arial 20'))
e8.place(x=150,y=210)

l9=Label(f4,text='Nationality',fg='black',bg='white',font=('Arial 13'))
l9.place(x=10,y=250)

n2 = ['Select', 'Australia','Brajil','Cnada', 'France','Italy',' India','Japan']
cb2 = ttk.Combobox(f4, value=n2, font='Arial 15')
cb2.place(x=150, y=250)
cb2.current(0)

l10=Label(f4,text='Id Proof Type :-',fg='black',bg='white',font=('Arial 13'))
l10.place(x=10,y=290)

n3 = ['Select','Aadhar Card','Pan Card']
cb3 = ttk.Combobox(f4, value=n3, font='Arial 15')
cb3.place(x=150, y=290)
cb3.current(0)

l11=Label(f4,text='Id Number',fg='black',bg='white',font=('Arial 13'))
l11.place(x=10,y=330)

e11=Entry(f4,fg='black',font=('Arial 20'))
e11.place(x=150,y=330)

l12=Label(f4,text='Adress :-',fg='black',bg='white',font=('Arial 13'))
l12.place(x=10,y=370)

e12=Entry(f4,fg='black',font=('Arial 20'))
e12.place(x=150,y=370)




l13=Label(f5,text='Search by :-',fg='black',bg='white',font=('Arial 13'))
l13.place(x=10,y=10)

n4=['select','customer ref','customer name','email id']
cb4 = ttk.Combobox(f5, value=n4, font='Arial 15')
cb4.place(x=130, y=10)
cb4.current(0)


e13=Entry(f5,fg='black',font=('Arial 15'),bd=2,relief='groove')
e13.place(x=400,y=10)

l77=Label(top,bg='WHITE',fg='Black',font=('arial 17 bold'))
l77.place(x=1310,y=155)
time()

b1 = Button(top,bg='white', text='REGISTRATION', font=("arial 15 bold"))
b1.place(x=0, y=150)

b2 = Button(top,bg='white', text='BOOKINGS', font=("arial 15 bold"),command=booking)
b2.place(x=167, y=150)

b3 = Button(top,bg='white', text='RECORDS', font=("arial 15 bold"),command=records)
b3.place(x=294, y=150)

b4 = Button(top,bg='white', text='ABOUT US', font=("arial 15 bold"),command=aboutus)
b4.place(x=411, y=150)

b5 = Button(top,bg='white', text='EXIT', font=("arial 15 bold"),command=exit)
b5.place(x=532, y=150)

b6 = Button(f4,bg='gray', text='ADD', font=("arial 15 bold"),command=insert)
b6.place(x=80, y=450)

b7 = Button(f4,bg='gray', text='UPDATE', font=("arial 15 bold"),command=update)
b7.place(x=140, y=450)

b8 = Button(f4,bg='gray', text='DELETE', font=("arial 15 bold"),command=delete)
b8.place(x=240, y=450)

b7 = Button(f5,bg='black', fg='white',text='Search', font=("arial 13 bold"),command=exit)
b7.place(x=650, y=10)

b8 = Button(f5, bg='black', fg='white',text='Show All', font=("arial 13 bold"),command=show)
b8.place(x=750, y=10)

top.mainloop()