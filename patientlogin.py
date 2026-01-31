import tkinter as tk
from tkinter import messagebox as mb
from tkinter import *
import mysql.connector as sql
from tkinter import ttk
import subprocess

root=tk.Tk()
root.title("INFOHUB")
root.geometry('405x400')
root.iconbitmap("Main.ico")
root.resizable(0, 0)
screen_width = root.winfo_screenwidth()

screen_height = root.winfo_screenheight()

position_top= int(screen_height/2 - 405/2)

position_right = int(screen_width / 2- 400/2)

root.geometry(f'{400}x{405}+{position_right}+{position_top}')
img1 = PhotoImage(file="login_pt2.png")
label1 = Label(
    root    ,
    image=img1
)
label1.place(x=-8, y=0)

con = sql.connect(host="localhost",user="root",password="bbit@123",database="bhm")
cursor = con.cursor()

def on_Name_click(event):
    if UnameE.get("1.0","end-1c") == "Enter your patient number":
        UnameE.delete("1.0", "end")
        UnameE.config(fg="black")

def on_Name_leave(event):
    if UnameE.get("1.0","end-1c") == "":
        UnameE.insert("1.0", "Enter your patient number")
        UnameE.config(fg="gray")




UnameE = Text(root,width=30, height=1,pady = 10,padx=10,borderwidth=2, relief=RIDGE )
UnameE.pack(pady = 5)
UnameE.insert("1.0", "Enter your patient number",)
UnameE.bind("<FocusIn>", on_Name_click)
UnameE.bind("<FocusOut>", on_Name_leave)
UnameE.place(relx=0.5,rely=0.45,anchor=CENTER)




def validateLogin():
    con = sql.connect(host="localhost", user="root", password="bbit@123", database="bhm")
    cur = con.cursor()
    ad = UnameE.get("1.0", "end-1c")
    
    
    a="SELECT * FROM Hos1 WHERE PATIENT_NO='{}'".format(ad)
    cur.execute(a)
    data = cur.fetchall()
    
    if data:
            mb.showinfo('Succesful',"Login succesful check details")
            try:
                open("datafile.txt","w").write(str(ad))
                root.destroy()
                pgname="python patientview.py"
                subprocess.run(pgname,shell=True,check=True)

            except Exception as e:
                print(f"Error:{e}")
            
            cursor.execute(a)
            data = cursor.fetchall()
          
    else:
        mb.showerror("Error", "Invalid Admission number or UID")
        print(ad)



button1 = Button(root,text = "Login and view details" ,command=validateLogin,padx=10,pady=1,font=("Timesnewroman",12,"bold"),borderwidth=3,bg="#57a1f8",fg='black',border=0,width=18)
button1.pack()
button1.place(relx=0.5,rely=0.75,anchor=CENTER)
def on_button_hover(event):
    button1.config(bg='#61C9A8', fg='black')
def on_button_leave(event):
    button1.config(bg='#57a1f8', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    button1.config(relief=tk.SUNKEN)


button1.bind("<Enter>", on_button_hover)
button1.bind("<Leave>", on_button_leave)
button1.bind("<ButtonPress-1>", on_button_click)
button1.bind("<ButtonRelease-1>", on_button_hover)

root.mainloop()

