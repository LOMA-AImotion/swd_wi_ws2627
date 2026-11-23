import tkinter
from tkinter import messagebox # sollte eigentlich über tkinter.messagebox genauso gehen ...
import webbrowser

def sag_servus():
    print("Servus")
    messagebox.showwarning("THI-WI-SWD", "Servus")
    webbrowser.open(texteingabe.get("1.0", "end-1c")) # get() liefert den Textinhalt des Textfeldes, "1.0" ist die erste Zeile, erstes Zeichen, "end-1c" ist das letzte Zeichen
    schaltflaeche.config(text="Servus gesagt") # ändert den Text der Schaltfläche
    schaltflaeche.config(state="disabled") # deaktiviert die Schaltfläche, damit sie nicht mehr gedrückt werden kann

haupt_fenster = tkinter.Tk()
texteingabe = tkinter.Text(haupt_fenster)
texteingabe.pack()

schaltflaeche = tkinter.Button(haupt_fenster, text="Sag Servus", command=sag_servus)
schaltflaeche.pack()

haupt_fenster.mainloop()