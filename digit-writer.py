import tkinter as tk

root = tk.Tk()

root.title("Digit Drawer")

root.geometry("500x500")

canvas = tk.Canvas(root, width=400, height=400, bg="white")
canvas.pack(pady=20)

root.mainloop()