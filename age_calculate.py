import tkinter as tk 
from tkinter import messagebox
from datetime import date,datetime
def calculate_age():
    dob_str =dob_entry .get()
    if not dob_str:
        messagebox. showerror("Error","Please entert Date of Birth")
        return
    try:
        dob =datetime .strptime(dob_str,"%Y-%m-%d").date()
    except ValueError:
        messagebox . showerror("Error","Invalid date format ! Use YYYY-MM-DD")
        return
    today =date .today()
    if dob > today:
        messagebox.showerror("Error","Date of Birth cannot be in the future")
        return 
    years=today.year - dob.year
    months=today.month -dob.month
    days =today.day -dob.day
    if days < 0:
        months -=1
        days +=(today.replace(day=1)-date (today.year,today.month-1,1)).days
    if months <0:
        years-=1
        months+=12
    result_label .config(text=f"Age:{years}Years,{months}Months,{days}Days")
# GUI setup
root=tk.Tk()
root.title("Age Calculator")
root.geometry("400x250")
root.resizable(False,False)
tk.Label(root,text="Age Calculator",font=("Arial",16,"bold")).pack(pady =10)
tk.Label(root,text="Enter Date of Birth(YYYY-MM-DD):").pack()
dob_entry =tk.Entry(root,width=20)
dob_entry.pack(pady=5)
tk.Button(root,text="Calculate Age",command=calculate_age).pack(pady=10)

result_label=tk.Label(root,text="",font=("Arial",12))
result_label.pack(pady=10)
root.mainloop()