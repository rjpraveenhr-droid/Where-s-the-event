
from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("After-School Routine Checker")
root.geometry("400x400")
root.configure(bg="#E6E6FA")
root.resizable(False, False)

# Heading
heading = Label(
    root,
    text="My After-School Routine",
    font=("Arial", 16, "bold"),
    bg="#E6E6FA",
    fg="#663399"
)
heading.pack(pady=15)

# Task entry
task_label = Label(
    root,
    text="Enter your task:",
    font=("Arial", 11),
    bg="#E6E6FA"
)
task_label.pack()

task_entry = Entry(root, font=("Arial", 12), width=25)
task_entry.pack(pady=8)

# Display last character
char_label = Label(
    root,
    text="Last character typed: None",
    font=("Arial", 10),
    bg="#E6E6FA",
    fg="#663399"
)
char_label.pack(pady=8)

def handle_keypress(event):
    char_label.config(text="Last character typed: " + event.char)

task_entry.bind("<Key>", handle_keypress)

# Routine area
routine = Label(
    root,
    text="Click here to view your routine!",
    font=("Arial", 11, "bold"),
    bg="#D8BFD8",
    fg="#4B0082",
    width=35,
    height=3
)
routine.pack(pady=15)

def handle_click(event):
    routine.config(text="You clicked the routine area!")

routine.bind("<Button-1>", handle_click)

# Next task
tasks = ["Complete homework", "Have a snack", "Play outside",
         "Study", "Practice hobbies"]

task_index = 0

def next_task():
    global task_index

    if task_entry.get() == "":
        messagebox.showwarning("Warning", "Please enter a task first!")
    else:
        messagebox.showinfo("Next Task", "Your next task is: " + tasks[task_index])
        task_index = (task_index + 1) % len(tasks)

# Button
button = Button(
    root,
    text="Check Next Task",
    command=next_task,
    bg="#9370DB",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=12,
    pady=6
)
button.pack(pady=10)

root.mainloop()
