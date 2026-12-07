# -*- coding: utf-8 -*-
"""
thi_quiz.py

Lädt die Quiz-Daten aus einer Textdatei wie in thi_quiz_data und startet die GUI von thi_quiz_gui.
Wenn eine Frage richtig beantwortet wird, wird die nächste Frage angezeigt.
 Wenn alle Fragen beantwortet wurden, beginne von vorne.
Created on Tue Nov 23 22:27:53 2021

@author: 
"""

import thi_quiz_data
import thi_quiz_gui as quiz_gui
from pathlib import Path

# lade Daten aus der Textdatei
quiz_data = thi_quiz_data.read_quiz_data(Path(__file__).resolve().parent / "quiz_functions.txt")

quiz_gui.main(quiz_data)