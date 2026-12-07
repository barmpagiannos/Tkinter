import tkinter as tk

window = tk.Tk()
window.title("Επισκέπτες")
window.geometry("400x300")

label = tk.Label(window, text="Καταγραφή Επισκεπτών", font=("Arial", 18), 
                fg="white", bg="#0BB577", padx=30, pady=10)
label.pack()

entry = tk.Entry(window)
entry.pack()

count = 0

def enter():
    global count

    name = entry.get().strip() # Παίρνω αυτό που γράφει το entry, βγάζοντας τα κενά.

    if name == "":
        label2.config(text="Γράψε πρώτα ένα όνομα!")
    else:
        label2.config(text=f"Καλώς ήρθες, {name}!")
        count += 1
        label3.config(text=f"Σύνολο επισκεπτών: {count}")
    entry.delete(0, tk.END)

def restart():
    global count

    count = 0
    label2.config(text="")
    label3.config(text="")
    entry.delete(0, tk.END)


button = tk.Button(window, text="Είσοδος", command=enter)
button.pack()

button2 = tk.Button(window, text="Restart", command=restart)
button2.pack()

label2 = tk.Label(window)
label2.pack()

label3 = tk.Label(window)
label3.pack()

exit_button = tk.Button(window, text="Exit", command=window.destroy)
exit_button.pack()

window.mainloop()
