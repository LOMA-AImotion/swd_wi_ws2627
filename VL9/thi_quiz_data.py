# -*- coding: utf-8 -*-
"""
thi_quiz_data.py

Liest eine Txt-Datei wie quiz_functions.txt und liefert die passende Datenstruktur zurück.

Created on Tue Nov 23 22:27:53 2021

@author: 
"""

def read_quiz_data(file_path: str):
    # Liefert ein Dictionary, das Fragen auf ein Tupel aus
    # (Antwortalternative als Liste, richtiger Index) abbildet
    # Die Datei enthält in der ersten Zeile die Anzahl der Fragen
    # Jede Frage besteht dann aus fünf Zeilen: Frage, Antwort 1, Antwort 2, Antwort 3, Antwort 4
    # Die richtige Antwort beginnt mit CORRECT:
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        num_questions = int(lines[0].strip())
        quiz_data = {}
        for i in range(num_questions):
            question = lines[1 + i * 5].strip()
            answers = [line.strip() for line in lines[2 + i * 5 : 6 + i * 5]]
            correct_answer_index = -1
            for j, answer in enumerate(answers):
                if answer.startswith("CORRECT:"):
                    correct_answer_index = j
                    answers[j] = answer[8:]  # Entferne "CORRECT:" vom Anfang
                    break
            if correct_answer_index == -1:
                raise ValueError("Keine korrekte Antwort gefunden")
            quiz_data[question] = (answers, correct_answer_index)
        return quiz_data

if __name__ == "__main__":
    # Teste die Funktion mit einer Beispiel-Datei
    from pathlib import Path
    quiz_data = read_quiz_data(Path(__file__).with_name("quiz_functions.txt"))
    print(quiz_data)
    print("-"*10)
    print(quiz_data.keys())