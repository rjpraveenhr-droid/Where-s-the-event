
from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Virus Scanner")
root.geometry("300x250")
root.configure(bg="#172554")


def msg():
    messagebox.showwarning("Alert!!", "Virus Threat")
    messagebox.showinfo("Alert!!", "Virus Threat")
    messagebox.showerror("Alert!!", "Virus Threat")
    messagebox.askquestion("Alert!!", "Virus Threat")
    messagebox.askokcancel("Alert!!", "Virus Threat")
    messagebox.askyesno("Alert!!", "Virus Threat")
    messagebox.askretrycancel("Alert!!", "Virus Threat")

heading = Label(
    root,
    text="VIRUS SCANNER",
    font=("Arial", 16, "bold"),
    bg="#172554",
    fg="white"
)
heading.pack(pady=30)

button = Button(
    root,
    text="Scan for Virus",
    command=msg,
    bg="#DC2626",
    fg="white",
    activebackground="#991B1B",
    activeforeground="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=8,
    relief=FLAT
)
button.pack(pady=15)

root.mainloop()
