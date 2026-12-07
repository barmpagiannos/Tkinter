import tkinter as tk

# An entry is a text field is a field where user can type one line of text.

window = tk.Tk()
window.title("MY APP")
window.geometry("300x200")

def greet():
    name = entry.get() # Παίρνει το κείμενο που βάλαμε στο entry.
    label.config(text="Hello " + name if name else "") # Βάζει αυτό το κείμενο στο label.
    entry.delete(0, tk.END) # Στο τέλος σβήνει το κείμενο που έγραψες στο entry.

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text="Greet", command=greet) # Όταν πατηθεί το κουμπί θα κληθεί η greet() και θα τυπώσει το κείμενο του entry.
button.pack()

label = tk.Label(window) # Αυτό το label θα εμφανιστεί με το πάτημα του κουμπιού, αφού είναι συνδεδεμένο με την greet() του button.
label.pack()

window.mainloop()
