import tkinter
from tkinter import messagebox
from functools import partial

haupt_fenster = tkinter.Tk()
haupt_fenster.title("THI-SWD Ziffernblock")
zaehler = 1

def button_gedrueckt(button_nr: int):
    messagebox.showinfo("THI", f"Button {button_nr} gedrückt")

# erzeuge die Buttons von 1-9 
for zeile in range(3):
    for spalte in range(3):
        button = tkinter.Button(haupt_fenster, text=str(zaehler), 
                                command=partial(button_gedrueckt, zaehler),
                                width=10, height=5)
        button.grid(row=zeile, column=spalte)
        zaehler = zaehler + 1

haupt_fenster.mainloop()