import tkinter as tk

window = tk.Tk()
window.geometry("300x200")
window.title("My App")

# command: choose a function that runs when the button is clicked.
def say_hello():
    label2.config(text="Button clicked") # config: changes the text of a label.

count = 0

def add_one():
    global count # Την κάνω global μεταβλητή για να την αλλάζω μέσα από την συνάρτηση. 
                 #Επειδή είναι έξω από τη συνάρτηση, για να είναι προσβάσιμη από όλο το scope του κώδικα.
    count += 1
    label3.config(text=count) # Κάθε φορά αλλάζω το text του label με τον αριθμό count.

label = tk.Label(window, text="A button!", bg="white")
label.pack()

button =  tk.Button(window, text="click", command=say_hello) # Όταν πατηθεί αυτό το κουμπί, καλεί την say_hello.
button.pack()

label2 = tk.Label(window) # Αυτό το label εμφανίζεται όταν πατηθεί το κουμπί, διότι είναι συνδεδεμένο με την say_hello().
                          # Χωρίς αρχικό text, εμφανίζεται κενό. Το κείμενο αλλάζει όταν πατηθεί το κουμπί.
label2.pack()

button2 = tk.Button(window, text="Add 1", command=add_one) # Όταν πατηθεί αυτό το κουμπί, καλεί την add_one.
button2.pack()

label3 = tk.Label(window, text="0") # Αυτό το label εμφανίζεται όταν πατηθεί το κουμπί 2, διότι είναι συνδεδεμένο με την add_one().
                                    # Αρχικό text = 0.
label3.pack()

button3 = tk.Button(window, text="Close", command=window.destroy) # Δεν χρειάζεται ειδική συνάρτηση. Είναι έτοιμη. Απλώς την καλείς.
button3.pack()

window.mainloop()