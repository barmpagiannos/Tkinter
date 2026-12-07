import tkinter as tk

window = tk.Tk() # Main window of the app. Stores it in variable window.
window.title("My First App") # App's title. Without one, the window is called tk.
window.geometry("300x200") # Windows's size.
window.mainloop() # Shows the window and keeps the app running until the window is closed.

# Code after mainloop doesn't run until window is closed.

# Things you put in a window, such as text, buttons and text fields are called widgets.
