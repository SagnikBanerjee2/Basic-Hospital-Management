import tkinter as tk
from tkinter import messagebox
from tkinter import *
import mysql.connector as sql
import subprocess

# Create the main window
root = tk.Tk()
img = PhotoImage(file="login_here.png")
label = Label(
    root,
    image=img
)
label.place(x=-2, y=0)

root.title("INFOHUB")
root.iconbitmap("Main.ico")
root.configure(bg="#A06CD5")
root.geometry("400x405")
root.resizable(0, 0)

screen_width = root.winfo_screenwidth()

screen_height = root.winfo_screenheight()

position_top= int(screen_height/2 - 400/2)

position_right = int(screen_width / 2- 405/2)

root.geometry(f'{405}x{400}+{position_right}+{position_top}')

def on_Name_click(event):
    if UnameE.get("1.0","end-1c") == "Enter Username":
        UnameE.delete("1.0", "end")
        UnameE.config(fg="black")

def on_Name_leave(event):
    if UnameE.get("1.0","end-1c") == "":
        UnameE.insert("1.0", "Enter Username")
        UnameE.config(fg="gray")
        

def on_Pass_click(event):
    if PassE.get("1.0","end-1c") == "Enter Password":
        PassE.delete("1.0", "end")
        PassE.config(fg="black")
        
        
def on_Pass_leave(event):
    if PassE.get("1.0","end-1c") == "":
        PassE.insert("1.0", "Enter Password")
        PassE.config(fg="gray")

        
UnameE = Text(root,width=30, height=1,pady = 10,padx=10,borderwidth=2, relief=RIDGE )
UnameE.pack(pady = 5)
UnameE.insert("1.0", "Enter Username",)
UnameE.bind("<FocusIn>", on_Name_click)
UnameE.bind("<FocusOut>", on_Name_leave)
UnameE.place(relx=0.5,rely=0.35,anchor=CENTER)


PassE = Text(root,width=30, height=1,pady = 10,padx=10,borderwidth=2,relief=RIDGE )
PassE.pack(pady = 15)
PassE.insert("1.0", "Enter Password")
PassE.bind("<FocusIn>", on_Pass_click)
PassE.bind("<FocusOut>", on_Pass_leave)
PassE.place(relx=0.5,rely=0.5,anchor=CENTER)

def validate_login():
    username = UnameE.get("1.0", "end-1c")
    password = PassE.get("1.0", "end-1c")
    
    # Replace with your actual authentication logic
    if username == "admin" and password == "password" :
        messagebox.showinfo("Login Successful", "Welcome (Admin)!")
        try:
            program_name = "python entry.py"
            root.destroy()
            subprocess.run(program_name, shell=True, check=True)
        except subprocess.CalledProcessError as e:
            print("Error running program:", e)
    else:
         messagebox.showerror("Login Failed", "Invalid username, password")


def on_button_hover(event):
    login_button.config(bg='#3083DC', fg='black')
def on_button_leave(event):
    login_button.config(bg='#57a1f8', fg='black')
# Function to change button appearance when clicked
def on_button_click(event):
    login_button.config(relief=tk.SUNKEN)
login_button = tk.Button(root, text="Login", command=validate_login,  font=("Timesnewroman",10,"bold"),width=30,border=0,bg="#57a1f8",cursor="hand2",fg="black")
login_button.place(x=85,y=250)


login_button.bind("<Enter>", on_button_hover)
login_button.bind("<Leave>", on_button_leave)
login_button.bind("<ButtonPress-1>", on_button_click)
login_button.bind("<ButtonRelease-1>", on_button_hover)

def signup():
    try:
        root.destroy()
        pgname="python patientlogin.py"
        subprocess.run(pgname,shell=True,check=True)

    except Exception as e:
        print(f"Error:{e}")


button2 = Button(root,text="Patient? Click here to login",width=39,pady=5,bg="#C3ACCE",fg="blue",cursor="hand2",border=0,command=signup,  font=("Timesnewroman",8,"bold"))
button2.pack()
button2.place(relx=0.5,rely=0.8,anchor=CENTER)
def on_button_hover(event):
    button2.config(bg='#61C9A8', fg='blue')
def on_button_leave(event):
    button2.config(bg='#C3ACCE', fg='blue')
# Function to change button appearance when clicked
def on_button_click(event):
    button2.config(relief=tk.SUNKEN)


button2.bind("<Enter>", on_button_hover)
button2.bind("<Leave>", on_button_leave)
button2.bind("<ButtonPress-1>", on_button_click)
button2.bind("<ButtonRelease-1>", on_button_hover)
root.mainloop()
