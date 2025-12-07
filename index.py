
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Omar Tariq Al-Husseini Al-Issawi App")

def show_msg():
    messagebox.showinfo("Message", "WelcomeOmar Tariq Al-Husseini Al-Issawi!")

tk.Button(root, text="Show Message", command=show_msg).pack(padx=40, pady=40)

root.mainloop()