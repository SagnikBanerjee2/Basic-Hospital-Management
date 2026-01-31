# Complete fixed script — copy & replace your file with this
import mysql.connector as sql
from tkinter import *
import tkinter.messagebox as mb
from tkinter import ttk
import tkinter as tk
import subprocess

# ---------------- DB Connection ----------------
# Change password/database if your local setup differs
try:
    con = sql.connect(host="localhost", user="root", password="bbit@123", database="bhm")
    cursor = con.cursor()
except Exception as e:
    mb.showerror("Database Error", f"Can't connect to DB:\n{e}")
    raise

# Ensure table exists (same schema as original)
cursor.execute(
    "CREATE TABLE IF NOT EXISTS hos1 ("
    "PATIENT_NO VARCHAR(20) NOT NULL PRIMARY KEY, "
    "NAME VARCHAR(20), "
    "AGE VARCHAR(25), "
    "GENDER VARCHAR(50), "
    "CONTACT_NO VARCHAR(25), "
    "ECG VARCHAR(25), "
    "TEMPERATURE INT(25), "
    "SPO2 VARCHAR(25))"
)
con.commit()

# ---------------- Main Window ----------------
main = tk.Tk()
main.title('INFOHUB')
try:
    main.iconbitmap("Main.ico")
except Exception:
    pass

main.geometry('1330x650')
main.resizable(0, 0)
main.config(bg='#E6C3FE')

# ---------------- Styling ----------------
style = ttk.Style()
try:
    style.theme_use("default")
except Exception:
    pass

# Treeview heading style (dark-blue heading, white text)
style.configure("Treeview.Heading",
                font=("Times New Roman", 12, "bold"),
                foreground="white",
                background="#0B3D91")
style.map("Treeview.Heading", background=[("selected", "#000000")])
# Treeview base row style and selection map
style.configure("Treeview",
                font=("Times New Roman", 11),
                rowheight=26)
style.map("Treeview", background=[("selected", "#000000")])

# Combobox custom style
style.configure("Custom.TCombobox",
                fieldbackground="#FFF7E6",
                background="#51A4D4",
                foreground="black",
                arrowcolor="#0B3D91",
                padding=2)

# ---------------- Layout variables ----------------
lf_bg = "#AEE9EC"
screen_width = main.winfo_screenwidth()
screen_height = main.winfo_screenheight()
position_top = int(screen_height / 2 - 650 / 2)
position_right = int(screen_width / 2 - 1300 / 2)
main.geometry(f'{1330}x{650}+{position_right}+{position_top}')

# ---------------- StringVars ----------------
pat_strvar = StringVar()
name_strvar = StringVar()
age_strvar = StringVar()
gender_strvar = StringVar()
contact_strvar = StringVar()
ecg_strvar = StringVar()
temp_strvar = StringVar()
spo2_strvar = StringVar()

# ---------------- Top & Frames ----------------
Label(main, text="BASIC HEALTH CAMP MANAGEMENT", font='algerian', bg='SkyBlue').pack(side=TOP, fill=X)

left_frame = Frame(main, bg=lf_bg)
left_frame.place(x=0, y=24, height=650, width=400)

# optional background image in left frame (keeps original look if file exists)
try:
    img = PhotoImage(file="bg.png")
    label = Label(left_frame, image=img)
    label.place(x=-100, y=-150)
except Exception:
    pass

right_frame = Frame(main, bg="#55EBF8")
right_frame.place(x=400, y=24, height=620, width=930)

# optional big image on main (keeps original if file exists)
try:
    img1 = PhotoImage(file="12.png")
    label1 = Label(
    right_frame    ,
    image=img1
    )
    label1.place(x=0, y=200)
except Exception:
    pass

# ---------------- Search area (in right_frame) ----------------
def search_by():
    search_column = search_combobox.get()
    search_value = field.get().strip()

    if not search_column or search_column == "SEARCH BY":
        mb.showerror("Error", "Please choose a search column.")
        return
    if not search_value:
        mb.showerror("Error", "Please enter a search value.")
        return

    valid_columns = {
        "Patient_No": "PATIENT_NO",
        "Name": "NAME",
        "Age": "AGE",
        "Gender": "GENDER",
        "Contact_number": "CONTACT_NO",
        "Ecg": "ECG",
        "Temp": "TEMPERATURE",  # fixed mapping
        "spo2": "SPO2",
    }

    if search_column not in valid_columns:
        mb.showerror("Error", "Invalid search column selected.")
        return

    try:
        # use a new cursor for the search to avoid state issues
        cur = con.cursor()
        query = f"SELECT * FROM hos1 WHERE {valid_columns[search_column]} LIKE %s"
        param = f"%{search_value}%"
        cur.execute(query, (param,))
        rows = cur.fetchall()

        tree.delete(*tree.get_children())
        if rows:
            for idx, row in enumerate(rows):
                tag = 'odd' if idx % 2 else 'even'
                tree.insert('', END, values=row, tags=(tag,))
        else:
            mb.showinfo("Search", "Data Not Found!")
    except sql.Error as e:
        mb.showerror("Database Error", str(e))


search = ["Patient_No", "Name", "Age", "Gender", "Contact_number", "Ecg", "Temp", "spo2"]
style.configure("CustomSearch.TCombobox", font=("Microsoft YaHei UI Light", 9))
search_combobox = ttk.Combobox(right_frame, values=search, state="readonly", style="Custom.TCombobox")
search_combobox.set("SEARCH BY")
search_combobox.place(x=20, y=30)

field = Entry(right_frame, width=25, fg='black', bg='white', border=0, font=('Microsoft YaHei UI Light', 8))
field.place(x=170, y=31)

def srh_enter(e): srh.config(bg='black', fg='white')
def srh_leave(e): srh.config(bg='white', fg='black')
def srh_click(e): srh.config(relief=tk.SUNKEN)

srh = tk.Button(right_frame, width=10, text='SEARCH', border=0, bg='white', cursor='hand2', fg='black', command=search_by)
srh.place(x=330, y=30)
srh.bind("<Enter>", srh_enter)
srh.bind("<Leave>", srh_leave)
srh.bind("<ButtonPress-1>", srh_click)
srh.bind("<ButtonRelease-1>", srh_enter)

# ---------------- Left frame labels & entries (preserved layout) ----------------
bg1 = "#77DEE0"
Label(left_frame, text="Enter details here!", font=("algerian", 24, "bold"), bg=bg1).place(x=30, y=10)

Label(left_frame, text="Patient_No", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=100)
Label(left_frame, text="Name", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=150)
Label(left_frame, text="Age ", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=200)
Label(left_frame, text="Gender", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=250)
Label(left_frame, text="Contact number", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=300)
Label(left_frame, text="ECG", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=350)
Label(left_frame, text="Temperature", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=400)
Label(left_frame, text="SPO2%", font=("TimesNewRoman", 12, "bold"), bg=lf_bg).place(x=30, y=450)

Entry(left_frame, width=19, textvariable=pat_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=100)
Entry(left_frame, width=19, textvariable=name_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=150)
Entry(left_frame, width=19, textvariable=age_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=200)
Entry(left_frame, width=19, textvariable=contact_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=300)
Entry(left_frame, width=19, textvariable=ecg_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=350)
Entry(left_frame, width=19, textvariable=temp_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=400)
Entry(left_frame, width=19, textvariable=spo2_strvar, font=("TimesNewRoman", 12), bg=bg1, bd=2, relief="solid").place(x=170, y=450)

otp1 = ['MALE', 'FEMALE', 'OTHERS']
bc = ttk.Combobox(left_frame, values=otp1, state="readonly", textvariable=gender_strvar, style="Custom.TCombobox")
bc.place(x=170, y=250, width=120)

# ---------------- Patient Records heading and tree ----------------
Label(right_frame, text='                                                                 Patient Records                                                                                    ',
      font='Algerian', bg='DarkBlue', fg='Orange').pack(side=TOP, fill=X)

tree = ttk.Treeview(right_frame, height=100, selectmode=BROWSE,
                    columns=('Patient_No', 'Name', "Age", "Gender", "Contact_number", "ECG", "Temp", "SPO2"))

# vertical scrollbar inside right_frame (keeps UI similar to original)
Y_scroller = Scrollbar(right_frame, orient=VERTICAL, command=tree.yview)
Y_scroller.pack(side=RIGHT, fill=Y)
tree.config(yscrollcommand=Y_scroller.set)

# Headings (Temperature label shown as "Temperature")
tree.heading('Patient_No', text='Patient_No', anchor=CENTER)
tree.heading('Name', text='Name', anchor=CENTER)
tree.heading('Age', text='Age', anchor=CENTER)
tree.heading('Gender', text='Gender', anchor=CENTER)
tree.heading('Contact_number', text='Contact number', anchor=CENTER)
tree.heading('ECG', text='ECG', anchor=CENTER)
tree.heading('Temp', text='Temperature', anchor=CENTER)
tree.heading('SPO2', text='SPO2', anchor=CENTER)

# Column widths (match original)
tree.column('#0', width=0, stretch=NO,anchor=CENTER)
tree.column('#1', width=80, stretch=NO,anchor=CENTER)
tree.column('#2', width=120, stretch=NO,anchor=CENTER)
tree.column('#3', width=80, stretch=NO,anchor=CENTER)
tree.column('#4', width=100, stretch=NO,anchor=CENTER)
tree.column('#5', width=120, stretch=NO,anchor=CENTER)
tree.column('#6', width=137, stretch=NO,anchor=CENTER)
tree.column('#7', width=137, stretch=NO,anchor=CENTER)
tree.column('#8', width=137, stretch=NO,anchor=CENTER)
tree.place(y=55, relwidth=0.98, relheight=1.0, relx=0)

# alternating row colors
tree.tag_configure('even', background="#FFFFFF")
tree.tag_configure('odd', background='#F3F6FF')
# ---------------- Functions for DB ops ----------------
def add_record():
    pat = pat_strvar.get().strip()
    name = name_strvar.get().strip()
    age = age_strvar.get().strip()
    gend = gender_strvar.get().strip()
    con_no = contact_strvar.get().strip()
    ecg = ecg_strvar.get().strip()
    temp = temp_strvar.get().strip()
    spo2 = spo2_strvar.get().strip()

    if not all([pat, name, age, gend, con_no, ecg, temp, spo2]):
        mb.showerror('Error!', "Please enter all the details!")
        return

    try:
        sql_insert = """
            INSERT INTO hos1 (PATIENT_NO, NAME, AGE, GENDER, CONTACT_NO, ECG, TEMPERATURE, SPO2)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql_insert, (pat, name, age, gend, con_no, ecg, temp, spo2))
        con.commit()
        mb.showinfo('Record Inserted', f"Record of {name} has been added successfully")
        display_records()
    except sql.IntegrityError:
        mb.showerror("Error", f"Patient number {pat} already exists! Please use the Update option instead.")
    except sql.Error as e:
        mb.showerror("Database Error", f"Operation failed:\n{e}")

def display_records():
    tree.delete(*tree.get_children())
    try:
        cursor.execute('SELECT * FROM hos1')
        data = cursor.fetchall()
        for idx, records in enumerate(data):
            tag = 'odd' if idx % 2 else 'even'
            tree.insert('', END, values=records, tags=(tag,))
    except sql.Error as e:
        mb.showerror("Database Error", str(e))

def remove_record():
    if not tree.selection():
        mb.showerror('Error!', 'Please select an item from the database')
        return
    current_item = tree.focus()
    if not current_item:
        mb.showerror('Error!', 'Please select an item from the database')
        return
    values = tree.item(current_item)
    selection = values["values"]
    patient_no = selection[0]
    try:
        cursor.execute('DELETE FROM hos1 WHERE PATIENT_NO=%s', (patient_no,))
        con.commit()
        mb.showinfo('Done', 'The record is deleted successfully.')
        display_records()
    except sql.Error as e:
        mb.showerror("Database Error", str(e))

def fetch_data(event):
    try:
        cursor_row = tree.focus()
        content = tree.item(cursor_row)
        row = content.get('values', ())
        if row:
            pat_strvar.set(row[0])
            name_strvar.set(row[1])
            age_strvar.set(row[2])
            gender_strvar.set(row[3])
            contact_strvar.set(row[4])
            ecg_strvar.set(row[5])
            temp_strvar.set(row[6])
            spo2_strvar.set(row[7])
    except Exception:
        # keep previous behaviour (clear name if something wrong)
        name_strvar.set("")

def update():
    pat = pat_strvar.get().strip()
    name = name_strvar.get().strip()
    age = age_strvar.get().strip()
    gend = gender_strvar.get().strip()
    con1 = contact_strvar.get().strip()
    ecg = ecg_strvar.get().strip()
    temp = temp_strvar.get().strip()
    spo2 = spo2_strvar.get().strip()

    if not all([pat, name, age, gend, con1, ecg, temp, spo2]):
        mb.showerror('Error!', "Please enter all the details!")
        return

    try:
        update_query = """
            UPDATE hos1 
            SET NAME=%s, AGE=%s, GENDER=%s, CONTACT_NO=%s, ECG=%s, TEMPERATURE=%s, SPO2=%s 
            WHERE PATIENT_NO=%s
        """
        data = (name, age, gend, con1, ecg, temp, spo2, pat)
        cursor.execute(update_query, data)
        con.commit()

        if cursor.rowcount == 0:
            mb.showwarning("Not Found", f"No record found with Patient Number {pat}")
        else:
            display_records()
            mb.showinfo("Successful", f"Record of {name} updated successfully")
    except sql.Error as e:
        mb.showerror("Database Error", str(e))

# ---------------- Buttons (with hover visual via lambdas) ----------------
s = Button(left_frame, text='Submit and Add Record', font=("Timesnewroman", 12, "bold"), width=20, border=0,
           bg='white', cursor='hand2', fg='black', command=add_record)
s.place(x=95, y=480)
s.bind("<Enter>", lambda e: s.config(bg='#61C9A8', fg='black'))
s.bind("<Leave>", lambda e: s.config(bg='white', fg='black'))
s.bind("<ButtonPress-1>", lambda e: s.config(relief=tk.SUNKEN))
s.bind("<ButtonRelease-1>", lambda e: s.config(bg='#61C9A8', fg='black'))

d = Button(left_frame, text='Delete Record', font=("Timesnewroman", 12, "bold"), command=remove_record, width=15,
           bg='white', cursor='hand2', fg='black', border=0)
d.place(x=30, y=520)
d.bind("<Enter>", lambda e: d.config(bg="#4CE2B3", fg='black'))
d.bind("<Leave>", lambda e: d.config(bg='white', fg='black'))
d.bind("<ButtonPress-1>", lambda e: d.config(relief=tk.SUNKEN))
d.bind("<ButtonRelease-1>", lambda e: d.config(bg="#4CE2B3", fg='black'))

v = Button(left_frame, text='Update Record', font=("Timesnewroman", 12, "bold"), command=update, width=15, bg="white",
           border=0, cursor='hand2', fg='black')
v.place(x=200, y=520)
v.bind("<Enter>", lambda e: v.config(bg='#61C9A8', fg='black'))
v.bind("<Leave>", lambda e: v.config(bg='white', fg='black'))
v.bind("<ButtonPress-1>", lambda e: v.config(relief=tk.SUNKEN))
v.bind("<ButtonRelease-1>", lambda e: v.config(bg='#61C9A8', fg='black'))
def reset_fields():
    pat_strvar.set("")
    name_strvar.set("")
    age_strvar.set("")
    gender_strvar.set("")
    contact_strvar.set("")
    ecg_strvar.set("")
    temp_strvar.set("")
    spo2_strvar.set("")


r = Button(left_frame, text='Reset Field', font=("Timesnewroman", 12, "bold"), command=reset_fields, width=20, bg="white",
           border=0)
r.place(x=95, y=560)
r.bind("<Enter>", lambda e: r.config(bg='#61C9A8', fg='black'))
r.bind("<Leave>", lambda e: r.config(bg='white', fg='black'))
r.bind("<ButtonPress-1>", lambda e: r.config(relief=tk.SUNKEN))
r.bind("<ButtonRelease-1>", lambda e: r.config(bg='#61C9A8', fg='black'))

# Back to login (signup) button (keeps your original subprocess)
def signup():
    try:
        main.destroy()
        pgname = "python infomanager.py"
        subprocess.run(pgname, shell=True, check=True)
    except Exception as e:
        print(f"Error:{e}")

button2 = Button(right_frame, text="<Back to login Page ", width=15, pady=2, bg="#55EBF8", fg="blue",
                 cursor="hand2", border=0, command=signup, font=("Timesnewroman", 8))
button2.pack()
button2.place(relx=0.93, rely=0.07, anchor=CENTER)
button2.bind("<Enter>", lambda e: button2.config(bg="#55EBF8" ,fg='blue'))
button2.bind("<Leave>", lambda e: button2.config(bg="#55EBF8", fg='blue'))
button2.bind("<ButtonPress-1>", lambda e: button2.config(relief=tk.SUNKEN))
button2.bind("<ButtonRelease-1>", lambda e: button2.config(bg='#E6C3FE', fg='blue'))

tree.bind("<ButtonRelease-1>", fetch_data)

# Load initial data
display_records()

main.update()
main.mainloop()
