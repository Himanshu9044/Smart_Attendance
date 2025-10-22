import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
import subprocess
import pandas as pd
import os

def register_student():
    name = simpledialog.askstring("Register Student", "Enter student name:")
    if name:
        subprocess.run(["python", "add_faces.py", name])
        messagebox.showinfo("Success", f"Images for {name} captured successfully!")
    else:
        messagebox.showwarning("Warning", "Name cannot be empty!")

def train_model():
    subprocess.run(["python", "train_model.py"])
    messagebox.showinfo("Success", "Model trained successfully!")

def start_attendance():
    messagebox.showinfo("Info", "Attendance marking started. Press 'q' in camera window to stop.")
    subprocess.run(["python", "attendance_module.py"])
    messagebox.showinfo("Info", "Attendance session completed!")

def view_attendance():
    if os.path.exists("attendance.csv"):
        df = pd.read_csv("attendance.csv")
        show_data(df)
    else:
        messagebox.showinfo("Info", "No attendance records found!")

def export_excel():
    if os.path.exists("attendance.csv"):
        df = pd.read_csv("attendance.csv")
        file_path = filedialog.asksaveasfilename(defaultextension=".xlsx",
                                                 filetypes=[("Excel files", "*.xlsx")])
        if file_path:
            df.to_excel(file_path, index=False)
            messagebox.showinfo("Success", f"Exported to {file_path}")
    else:
        messagebox.showinfo("Info", "No attendance data available")

def filter_by_date():
    if os.path.exists("attendance.csv"):
        date = simpledialog.askstring("Filter", "Enter date (YYYY-MM-DD):")
        if date:
            df = pd.read_csv("attendance.csv")
            filtered = df[df["Date"] == date]
            if filtered.empty:
                messagebox.showinfo("Info", f"No records found for {date}")
            else:
                show_data(filtered)
    else:
        messagebox.showinfo("Info", "No attendance records found!")

def show_data(df):
    top = tk.Toplevel()
    top.title("Attendance Records")
    text = tk.Text(top, wrap=tk.WORD, width=80, height=20)
    text.pack(padx=10, pady=10)
    text.insert(tk.END, df.to_string(index=False))

window = tk.Tk()
window.title("Smart Attendance System")
window.geometry("400x500")
window.resizable(False, False)

tk.Label(window, text="SMART ATTENDANCE SYSTEM", font=("Arial", 16, "bold")).pack(pady=20)

tk.Button(window, text="Register Student", command=register_student, width=25, height=2).pack(pady=8)
tk.Button(window, text="Train Model", command=train_model, width=25, height=2).pack(pady=8)
tk.Button(window, text="Start Attendance", command=start_attendance, width=25, height=2).pack(pady=8)
tk.Button(window, text="View Attendance", command=view_attendance, width=25, height=2).pack(pady=8)
tk.Button(window, text="Filter by Date", command=filter_by_date, width=25, height=2).pack(pady=8)
tk.Button(window, text="Export to Excel", command=export_excel, width=25, height=2).pack(pady=8)
tk.Button(window, text="Exit", command=window.quit, width=25, height=2, bg="red", fg="white").pack(pady=8)

window.mainloop()
