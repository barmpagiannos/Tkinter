import tkinter as tk

window = tk.Tk()
window.title("Mini Project")
window.geometry("600x400")

count = 0

def add_one(): # Μέτρα πόσες φορές πατήθηκε το κουμπί.
    global count
    count += 1
    label.config(text=f"Το κουμπί πατήθηκε {count} φορές")

def restart():
    global count
    count = 0 # Μηδενισμός μετρητή.
    label.config(text=f"Το κουμπί πατήθηκε {count} φορές")

button = tk.Button(window, text="Click", command=add_one) # Αυτό το κουμπί ελέγχει το label.
button.pack()

label = tk.Label(window, text="Το κουμπί πατήθηκε 0 φορές") # Βάζω ένα αρχικό κείμενο.
label.pack()

button2 = tk.Button(window, text="Restart", command=restart) # Κι αυτό το κουμπί ελέγχει το ίδιο label.
button2.pack()

button3 = tk.Button(window, text="Quit", command=window.destroy)
button3.pack()

window.mainloop()