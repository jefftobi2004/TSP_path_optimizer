import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

def algorithm1():
    result = "Result of Algorithm 1"
    messagebox.showinfo("Algorithm 1", result)

def algorithm2():
    result = "Result of Algorithm 2"
    messagebox.showinfo("Algorithm 2", result)

def algorithm3():
    result = "Result of Algorithm 3"
    messagebox.showinfo("Algorithm 3", result)

root = tk.Tk()
root.title("Algorithm Visualizer")

background_image = Image.open("images/USMap.png")
background_photo = ImageTk.PhotoImage(background_image)

background_label = tk.Label(root, image=background_photo)
background_label.place(relwidth=1, relheight=1)

button1 = tk.Button(root, text="Run Algorithm 1", command=algorithm1)
button1.pack(pady=10)

button2 = tk.Button(root, text="Run Algorithm 2", command=algorithm2)
button2.pack(pady=10)

button3 = tk.Button(root, text="Run Algorithm 3", command=algorithm3)
button3.pack(pady=10)

root.mainloop()
