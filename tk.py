import tkinter as tk
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = tk.Tk()
root.geometry("500x500")
root.title("Main Window")
label = tk.Label(root, text="Welcome to the tkinter wigets lesson!")

label.pack()

messagebox.askquestion("Question Box", "Do you wish to continue")

top = Toplevel()
top.geometry("200x200")
top.title("Top Window")

upload = Image.open("img.jpg")
image = ImageTk.PhotoImage(upload)
label2 = Label(root, image=image, height=200, width=200)
label.place(x=50, y=0)

top.mainloop()
root.mainloop()