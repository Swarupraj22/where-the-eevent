from tkinter import *

window=Tk()
window.title("Event Handler")

window.geometry("200x200")

def handle_keypress(event):
    print("Key pressed:", event.char)

window.bind("<Key>", handle_keypress)

def handle_mouse_click(event):
    print("Butten Clicked at:", )

b1=Button(window, text="Click Me")
b1.pack()

b1.bind("<Button-1>", handle_mouse_click)

window.mainloop()