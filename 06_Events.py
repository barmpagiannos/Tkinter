import tkinter as tk

# An event is something the user does, like pressing a key or clicking the mouse.
# command runs a function when a button is pressed.
# bind() connects an event to a function.

window = tk.Tk()
window2 = tk.Tk()
window3 = tk.Tk()
window.geometry("300x200")
window2.geometry("300x200")
window3.geometry("300x200")

def greet(event):
    name = entry.get() # Παίρνει το κείμενο που γράφουμε στο entry.
    label.config(text=f"Hello, {name}")

def show_key(event):
    label2.config(text=event.keysym)

def click(event):
    position = f"x = {event.x}, y = {event.y}"
    label3.config(text=position)

entry = tk.Entry(window)
entry.pack()
entry.bind("<Return>", greet) # Όταν πατήσεις Enter αφού έχεις πατήσει το entry, καλείται η greet().

label = tk.Label(window)
label.pack()

window2.bind("<Key>", show_key)

label2 = tk.Label(window2, text="Press a key", font=("Arial", 20))
label2.pack()

window3.bind("<Button-1>", click)

label3 = tk.Label(window3, text="Click anywhere")
label3.pack()

window.mainloop()
window2.mainloop()
