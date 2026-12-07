import tkinter as tk

# Layout is how the widgets are placed in the window.
# There are two ways to do it:

# pack() puts the widgets after each other
# grid() puts the widgets in rows and columns

window = tk.Tk()
window.title("Window")
window.geometry("300x200")

button1 = tk.Button(window, text="One")
button1.pack()
button2 = tk.Button(window, text="Two")
button2.pack()
button3 = tk.Button(window, text="Three")
button3.pack()

window2 = tk.Tk()
window2.title("Window 2")
window2.geometry("300x200")

button1 = tk.Button(window2, text="One")
button1.pack(side="left", padx=10)
button2 = tk.Button(window2, text="Two")
button2.pack(side="left", padx=10)
button3 = tk.Button(window2, text="Three")
button3.pack(side="left", padx=10)

label = tk.Label(window, text="My App", bg="red")
label.pack(fill="x")

window3 = tk.Tk()
window3.title("Window 3")
window3.geometry("300x200")

label1 = tk.Label(window3, text="Name")
label1.grid(row=0, column=0)
entry1 = tk.Entry(window3)
entry1.grid(row=0, column=1)

label2 = tk.Label(window3, text="Password")
label2.grid(row=1, column=0)
entry2 = tk.Entry(window3)
entry2.grid(row=1, column=1)

window4 = tk.Tk()
window4.title("Window 4")
window4.geometry("300x200")

form = tk.Frame(window4) # A frame called form inside the window 4.
form.pack(pady=10)

label3 = tk.Label(form, text="Name") # A label inside form of window 4.
label3.grid(row=0, column=0)
entry3 = tk.Entry(form)
entry3.grid(row=0, column=1)

label4 = tk.Label(form, text="Password")
label4.grid(row=1, column=0)
entry4 = tk.Entry(form)
entry4.grid(row=1, column=1)

button4 = tk.Button(window4, text="Send") # A button inside window 4, but outside form.
button4.pack()

window.mainloop()
window2.mainloop()
window3.mainloop()
window4.mainloop()
