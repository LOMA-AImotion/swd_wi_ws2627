import passwort_generator

print(passwort_generator.generiere_passwort())
next_password = input("Noch ein Passwort? (j|n)")

while next_password == "j":
    print(passwort_generator.generiere_passwort())
    next_password = input("Noch ein Passwort? (j|n)")