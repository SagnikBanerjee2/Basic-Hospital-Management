import tkinter as tk
from tkinter import messagebox as mb
from tkinter import *
import mysql.connector as sql
from tkinter import ttk
import subprocess
import re
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from datetime import datetime

# ---------------- Database Connection ----------------
con = sql.connect(host="localhost", user="root", password="bbit@123", database="bhm")
cur = con.cursor()

# ---------------- Main Window ----------------
root = tk.Tk()
root.title("PATIENT RECORD")
root.geometry('750x400')
root.iconbitmap("Main.ico")

img = PhotoImage(file="ptvw3.png")
label = Label(root, image=img)
label.place(x=-2, y=0)

# Center window
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
position_top = int(screen_height / 2 - 400 / 2)
position_right = int(screen_width / 2 - 750 / 2)
root.geometry(f'{750}x{400}+{position_right}+{position_top}')

# ---------------- Fetch Patient Data ----------------
d = open("datafile.txt", "r").read().strip()
cur.execute("SELECT * FROM hos1 WHERE PATIENT_NO = %s", (d,))
row = cur.fetchone()

if not row:
    mb.showerror("Error", f"No patient found with ID {d}")
    root.destroy()
    exit()

data2 = list(row)

# ---------------- Scrollable Frame ----------------
Bframe = Frame(root, width=190, height=280, highlightbackground="black", highlightthickness=5)
Bframe.place(x=40, y=90)

canvasscroll = Canvas(Bframe, bg="lightyellow", width=190, height=280, border=2)
canvasscroll.pack(side="left", fill="both")

frame = Frame(canvasscroll, bg="lightyellow")

scrollbar = ttk.Scrollbar(Bframe, orient="vertical", command=canvasscroll.yview)
scrollbar.pack(side="right", fill=Y)

canvasscroll.config(yscrollcommand=scrollbar.set)
canvasscroll.create_window((0, 0), window=frame, anchor="nw")

def update_canvas(event=None):
    canvasscroll.config(scrollregion=canvasscroll.bbox("all"))

canvasscroll.bind("<Configure>", update_canvas)

def on_mousewheel(event):
    try:
        canvasscroll.yview_scroll(-1 * (event.delta // 120), "units")
    except:
        pass

root.bind("<MouseWheel>", on_mousewheel)

# ---------------- Patient Info Labels ----------------
Label(frame, text="         Patient details   ", font=("Times New Roman", 15, "bold"), bg="lightyellow").pack(anchor="w")

Label(frame, text="Patient Number:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
Label(frame, text=data2[0], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="Name:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
Label(frame, text=data2[1], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="Age:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
Label(frame, text=data2[2], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="Gender:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
Label(frame, text=data2[3], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="Contact Number:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
Label(frame, text=data2[4], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="ECG:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
ecg = float(data2[5])
Label(frame, text=data2[5], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

if ecg>=60 and ecg<=100:
    Label(frame, text="NORMAL", font=("fnt", 12), fg="white", bg="#3e8216").pack(anchor="w")
else:
    Label(frame, text="ABNORMAL", font=("fnt", 12), fg="white", bg="#871904").pack(anchor="w")
    Label(frame, text="CONSULT DOCTOR!!", font=("fnt", 7), fg="white", bg="#871904").pack(anchor="w")


canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="Temperature:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
t = float(data2[6])
if 95.0 <= t <= 99.0:
    Label(frame, text=data2[6], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")
    Label(frame, text='NORMAL', font=("fnt", 12), fg="white", bg="#3e8216").pack(anchor="w")
else:
    Label(frame, text=data2[6], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")
    Label(frame, text="ABNORMAL", font=("fnt", 12), fg="white", bg="#871904").pack(anchor="w")
    Label(frame, text="CONSULT DOCTOR!!", font=("fnt", 12), fg="white", bg="#871904").pack(anchor="w")

canvas1 = Canvas(frame, width=295, height=3, highlightthickness=0, bg="lightyellow")
canvas1.pack(anchor="w")
canvas1.create_line(0, 2, 195, 2)

Label(frame, text="SPO2:", font=("fnt", 10, "bold"), fg="#4f4f4f", bg="lightyellow").pack(anchor="w")
spo2 = float(data2[7])
Label(frame, text=data2[7], font=("fnt", 12), fg="black", bg="lightyellow").pack(anchor="w")

if spo2 >= 95:
    Label(frame, text="NORMAL", font=("fnt", 12), fg="white", bg="#3e8216").pack(anchor="w")
else:
    Label(frame, text="ABNORMAL", font=("fnt", 12), fg="white", bg="#871904").pack(anchor="w")
    Label(frame, text="CONSULT DOCTOR!!", font=("fnt", 12), fg="white", bg="#871904").pack(anchor="w")


# ---------------- Back Button ----------------
def signup():
    try:
        root.destroy()
        pgname = "python patientlogin.py"
        subprocess.run(pgname, shell=True, check=True)
    except Exception as e:
        print(f"Error: {e}")

button2 = Button(root, text="< Back to login Page", width=20, pady=5,
                 bg="#57a1f8", fg="black", cursor="hand2", border=0,
                 command=signup, font=("Times New Roman", 8, "bold"))
button2.place(relx=0.88, rely=0.92, anchor=CENTER)

def on_button_hover(event):
    button2.config(bg='#61C9A8', fg='black')

def on_button_leave(event):
    button2.config(bg='#57a1f8', fg='black')

def on_button_click(event):
    button2.config(relief=tk.SUNKEN)

button2.bind("<Enter>", on_button_hover)
button2.bind("<Leave>", on_button_leave)
button2.bind("<ButtonPress-1>", on_button_click)
button2.bind("<ButtonRelease-1>", on_button_hover)

# ---------------- PDF Export ----------------
def export_pdf():
    try:
        patient_no = str(data2[0])
        patient_name = re.sub(r'[^A-Za-z0-9_]', '_', str(data2[1]))  # safe filename
        pdf_file = f"{patient_no}_{patient_name}.pdf"
        doc = SimpleDocTemplate(pdf_file, pagesize=letter)

        # ---------------- Date ----------------
        today = datetime.today().strftime("%d-%m-%Y")
        date_para = Table(
            [[f"Date: {today}"]],
            colWidths=[400]
        )
        date_para.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("FONTNAME", (0, 0), (-1, -1), "Times-Roman"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
        ]))

        # ---------------- Title ----------------
        title = Table(
            [["Patient Health Report"]],
            colWidths=[400]
        )
        title.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, -1), "Times-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 14),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ]))

        # ---------------- Condition Checks ----------------
        temp = float(data2[6])
        temp_status = "NORMAL" if 95.0 <= temp <= 99.0 else "ABNORMAL - CONSULT DOCTOR"

        spo2 = float(data2[7])
        spo2_status = "NORMAL" if spo2 >= 95 else "ABNORMAL - CONSULT DOCTOR"

        ecg_value = int(data2[5])
        ecg_status = "NORMAL" if ecg_value>=60 and ecg_value<=100 else "ABNORMAL - CONSULT DOCTOR"

        # ---------------- Patient Data Table ----------------
        data = [
            ["Field", "Value"],
            ["Patient No", data2[0]],
            ["Name", data2[1]],
            ["Age", data2[2]],
            ["Gender", data2[3]],
            ["Contact Number", data2[4]],
            ["ECG", data2[5]],
            ["ECG Condition", ecg_status],
            ["Temperature", data2[6]],
            ["Temperature Condition", temp_status],
            ["SPO2", data2[7]],
            ["SPO2 Condition", spo2_status],
        ]

        table = Table(data, colWidths=[150, 250])
        style = TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ])
        table.setStyle(style)

        # ---------------- Build PDF ----------------
        doc.build([date_para, title, table])
        mb.showinfo("Success", f"Report saved as {pdf_file}")

    except Exception as e:
        mb.showerror("Error", str(e))

button_pdf = Button(root, text="Download PDF", width=20, pady=5,
                    bg="#4CAF50", fg="white", cursor="hand2", border=0,
                    command=export_pdf, font=("Times New Roman", 10, "bold"))
button_pdf.place(relx=0.7, rely=0.92, anchor=CENTER)

# ---------------- Run App ----------------
root.mainloop()
