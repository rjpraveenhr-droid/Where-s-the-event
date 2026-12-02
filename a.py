
from tkinter import *

window = Tk()
window.title("Event Handler")
window.geometry("300x250")
window.configure(bg="#8522C7")

def handle_keypress(event):
    print("You pressed:", event.char)

window.bind("<Key>", handle_keypress)

def handle_click(event):
    print("\nThe button was clicked")

button = Button(
    window,
    text="Click me!",
    bg="#9370DB",
    fg="white",
    activebackground="#663399",
    activeforeground="white",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=8
)

button.pack(pady=70)
button.bind("<Button-1>", handle_click)

window.mainloop()
