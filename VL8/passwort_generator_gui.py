import tkinter as tk
from passwort_generator import generiere_passwort   

def button_gedrueckt():
    neues_passwort = generiere_passwort()
    print(neues_passwort)
    passwort_label.config(text=f"Generiertes Passwort:\n{neues_passwort}")

haupt_fenster = tk.Tk()
haupt_fenster.title("Passwort Generator")

haupt_fenster.geometry("400x200")

passwort_label = tk.Label(haupt_fenster, text="Generiertes Passwort:0000")
passwort_label.pack()

generiere_passwort_btn = tk.Button(haupt_fenster, 
                                   text="Generiere Passwort",
                                   command=button_gedrueckt)
generiere_passwort_btn.pack()

haupt_fenster.mainloop()