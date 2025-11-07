import tkinter as tk
from tkinter import messagebox

tasks = []

def addTask():
    task = task_entry.get()
    if task:
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

def deleteTask():
    try:
        selected_index = task_listbox.curselection()[0]
        task = tasks.pop(selected_index)
        update_listbox()
        messagebox.showinfo("Deleted", f"Task '{task}' removed.")
    except IndexError:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

def update_listbox():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, task)

# --- GUI Setup ---
root = tk.Tk()
root.title("Simple To-Do List App")
root.geometry("400x400")
root.resizable(False, False)

# Entry for task input
task_entry = tk.Entry(root, width=40)
task_entry.pack(pady=10)

# Buttons
add_button = tk.Button(root, text="Add Task", width=15, command=addTask)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", width=15, command=deleteTask)
delete_button.pack(pady=5)

# Listbox for tasks
task_listbox = tk.Listbox(root, width=50, height=15)
task_listbox.pack(pady=10)

# Quit button
quit_button = tk.Button(root, text="Quit", width=15, command=root.quit)
quit_button.pack(pady=5)

root.mainloop()
