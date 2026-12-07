# Python Tkinter — Σημειώσεις & Ασκήσεις

Προσωπικό αποθετήριο εκμάθησης της βιβλιοθήκης **Tkinter** της Python για τη δημιουργία γραφικών διεπαφών (GUI), από τα βασικά παράθυρα και widgets μέχρι layouts, events και μικρά mini projects.

---

## Περιεχόμενα

| Αρχείο | Περιγραφή |
| :--- | :--- |
| `01_Intro.py` | Δημιουργία βασικού παραθύρου (`Tk`), τίτλος (`title`), μέγεθος (`geometry`) και `mainloop()`. |
| `02_Label.py` | Εμφάνιση κειμένου με `Label`, τοποθέτηση με `pack()` και μορφοποίηση (`font`, `fg`, `bg`, `padx`, `pady`). |
| `03_Button.py` | Κουμπιά (`Button`), εκτέλεση συναρτήσεων με `command`, ενημέρωση `Label` με `config()`, χρήση `global` μετρητή και κλείσιμο με `window.destroy`. |
| `03_Button_mini_project.py` | **Mini Project 1:** Μετρητής πατημάτων κουμπιού με επιλογές `Click`, `Restart` και `Quit`. |
| `04_Entry.py` | Πεδία εισαγωγής κειμένου (`Entry`), ανάγνωση με `.get()` και καθαρισμός με `.delete(0, tk.END)`. |
| `04_Mini_Project.md` | Εκφώνηση για το δεύτερο mini project. |
| `04_Mini_Project.py` | **Mini Project 2:** Εφαρμογή «Καταγραφή Επισκεπτών» με `Entry`, καλωσόρισμα, έλεγχο κενού, μετρητή επισκεπτών, `Restart` και `Exit`. |
| `05_Layout.py` | Διάταξη στοιχείων (Layout) με `pack()` (`side`, `padx`, `fill`), `grid()` (`row`, `column`) και ομαδοποίηση με `Frame`. |
| `06_Events.py` | Διαχείριση συμβάντων (Events) με `.bind()` για πλήκτρο Enter (`<Return>`), πληκτρολόγιο (`<Key>`) και κλικ ποντικιού (`<Button-1>`). |

---

## Εκτέλεση

Η βιβλιοθήκη `tkinter` περιλαμβάνεται στην επίσημη εγκατάσταση της Python (δεν απαιτεί επιπλέον πακέτα).

```bash
# Κλωνοποίηση του αποθετηρίου
git clone <url-του-repo>
cd Tkinter

# Εκτέλεση οποιουδήποτε παραδείγματος
python 01_Intro.py
```
