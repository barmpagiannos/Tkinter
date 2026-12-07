import tkinter as tk

# A label shows text in the window.
window = tk.Tk()
window.geometry("300x200")
window.title("My App")

label = tk.Label(window, text="Hello!") # Βάζει το text στο window. Δημιουργεί το label.
label.pack() # Τοποθετεί το label στο window, στο κέντρο και ψηλά.

# font: ορίζεις το font και το size.

label2 = tk.Label(window, text="Γειά σας!", font=("Arial", 24))
label2.pack()

# fg: text color (foreground color)
# bg: background color. Hex values or "red" etc.

# padx: μεγαλώνω οριζόντια το label.
# pady: μεγαλώνω κάθετα το label.

label3 = tk.Label(window, text="Βασίλης", fg="white", bg="#0BB577",
                  padx=30, pady=20)
label3.pack()

window.mainloop()

