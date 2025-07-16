import tkinter as tk
from tkinter import messagebox
import os

def save_data():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    
    if not name or not email:
        messagebox.showwarning("Input Error", "Both fields are required.")
        return
    
    with open("data.txt", "a") as file:
        file.write(f"Name: {name}, Email: {email}\n")
        
    messagebox.showinfo("Success", "Data saved successfully.")
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    
app = tk.Tk()
app.title("Simple Data Entry App")
app.geometry("300x200")
app.resizable(False, False)

tk.Label(app, text="Name:").pack(pady=(20, 5))
name_entry = tk.Entry(app, width=30)
name_entry.pack()

tk.Label(app, text="Email:").pack(pady=(10, 5))
email_entry = tk.Entry(app, width=30)
email_entry.pack()

tk.Button(app, text="Save", command=save_data).pack(pady=20)

app.mainloop()