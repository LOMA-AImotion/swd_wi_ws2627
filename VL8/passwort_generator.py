import random
import file_reader

adjektive = file_reader.zeilen_lesen("adjektive.txt")   
nomen_liste = file_reader.zeilen_lesen("nomen.txt")

def generiere_passwort():
    # Ziehe ein zufälliges Adjektiv
    adjektiv = random.choice(adjektive)
    # Ziehe ein Nomen
    nomen = random.choice(nomen_liste)
    # Ziehe eine Zahl zwischen 0 und 100
    zahl = random.randint(0, 100)
    # Ziehe ein Sonderzeichen
    sonderzeichen = random.choice("!@#$%^&*()-+~§")
    # Füge zusammen und gebe zurück
    return f"{adjektiv}{nomen}{zahl}{sonderzeichen}"

if __name__ == "__main__": 
    # nur wenn diese Datei (passwort_generator.py) direkt ausgeführt wird, 
    # nicht wenn sie importiert wird
    for i in range(5):
        print(generiere_passwort())