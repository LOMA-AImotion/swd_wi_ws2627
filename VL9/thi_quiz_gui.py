# -*- coding: utf-8 -*-
"""

thi_quiz_gui.py

Erstellt die tkinter-GUI für das Quiz und verwendet die Datenstruktur aus thi_quiz_data.py.
Erste Zeile enthält ein Logo, gefolgt von der Frage und vier Antwortmöglichkeiten in Buttons

Created on Tue Nov 23 22:27:53 2021

@author: 
"""
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

# Mockup-Daten für die dargestellte Quizfrage
QUESTION = "Wieviel ist 2 +2?"
ANSWERS = ["A) 4", "B) 5", "C) 6", "D) 7"]
CORRECT_ANSWER = 0


def main(quiz_data: dict):
	root = tk.Tk()
	root.title("SWD-Quiz")
	root.geometry("900x600")
	root.resizable(False, False)
	root.configure(bg="white")

	canvas = tk.Canvas(root, width=900, height=600, bg="white",
					   highlightthickness=0)
	canvas.pack(fill="both", expand=True)


	# Quiz-Logo und Titel
	logo = tk.PhotoImage(file=str(Path(__file__).resolve().parent / "quiz_logo.png"))
	canvas.create_image(450, 125, image=logo)

	questions = list(quiz_data.items())
	current_question = {"index": 0}
	question_text = canvas.create_text(
		104, 220, anchor="nw", text="",
		font=("Arial", 18, "bold"), fill="black", width=690
	)
	feedback = canvas.create_text(438, 535, text="", fill="#333333",
								 font=("Arial", 14))

	answer_buttons = []

	def show_question(index):
		current_question["index"] = index
		question, (answers, correct_answer) = questions[index]
		canvas.itemconfigure(question_text, text=question)
		for button, answer in zip(answer_buttons, answers):
			button.configure(text=answer, state="normal")
		canvas.itemconfigure(feedback, text="")

	def select_answer(index):
		_, (_, correct_answer) = questions[current_question["index"]]
		if index == correct_answer:
			messagebox.showinfo("Richtig!", "Das ist die richtige Antwort.")
			next_index = current_question["index"] + 1
			if next_index < len(questions):
				show_question(next_index)
			else:
				canvas.itemconfigure(feedback, text="Alle Fragen beantwortet!")
				for button in answer_buttons:
					button.configure(state="disabled")
		else:
			messagebox.showerror("Falsch", "Leider falsch – versuch es noch einmal.")

	positions = [(87, 299), (465, 297), (87, 413), (465, 413)] # wäre schöner mit grid()
	for index, (x, y) in enumerate(positions):
		button = tk.Button(
			root, text="", command=lambda i=index: select_answer(i),
			font=("Arial", 13), wraplength=235, justify="center",
			bg="white", fg="black",
			activebackground="#f2f2f2", relief="solid", bd=2,
			highlightthickness=0, cursor="hand2"
		)
		answer_buttons.append(button)
		canvas.create_window(x, y, anchor="nw", width=255, height=80,
							 window=button)

	show_question(0)
	root.mainloop()


if __name__ == "__main__":
	quiz_data = {
        QUESTION: (ANSWERS, CORRECT_ANSWER),
        "Was ist die Hauptstadt von Frankreich?": (["A) Berlin", "B) Paris", "C) Rom", "D) London"], 1)
    }
	main(quiz_data)

