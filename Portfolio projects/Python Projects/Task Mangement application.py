import customtkinter as ctk
from tkinter import messagebox, Listbox, END

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

tasks = []

# --- Functions ---
def add_task():
    task = task_entry.get().strip()
    if task:
        tasks.append({"task": task, "completed": False})
        update_listbox()
        task_entry.delete(0, END)
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def update_listbox():
    task_listbox.delete(0, END)
    for i, t in enumerate(tasks):
        status = "✔" if t["completed"] else "✗"
        task_listbox.insert(END, f"{i+1}. {t['task']}   [{status}]")

def mark_completed():
    selected = task_listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a task to mark as completed!")
        return
    index = selected[0]
    tasks[index]["completed"] = True
    update_listbox()

def delete_task():
    selected = task_listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a task to delete!")
        return
    index = selected[0]
    tasks.pop(index)
    update_listbox()

# --- Main Window ---
app = ctk.CTk()
app.title("Task Management Application")
app.geometry("500x500")

# Title Label
title_label = ctk.CTkLabel(app, text="Task Manager", font=("Arial", 26, "bold"))
title_label.pack(pady=15)

# Task Entry
task_entry = ctk.CTkEntry(app, width=300, placeholder_text="Enter a new task...")
task_entry.pack(pady=10)

# Add Button
add_button = ctk.CTkButton(app, text="Add Task", width=150, command=add_task)
add_button.pack(pady=5)

# Task Listbox (tkinter Listbox inside CTk frame)
task_listbox = Listbox(app, width=50, height=10)
task_listbox.pack(pady=20)
        
# Buttons Frame
btn_frame = ctk.CTkFrame(app)
btn_frame.pack(pady=10)

# Mark Completed Button
complete_button = ctk.CTkButton(btn_frame, text="Mark Completed", width=150, command=mark_completed)
complete_button.grid(row=0, column=0, padx=10)

# Delete Button
delete_button = ctk.CTkButton(btn_frame, text="Delete Task", width=150, command=delete_task)
delete_button.grid(row=0, column=1, padx=10)

# Run App
app.mainloop()

