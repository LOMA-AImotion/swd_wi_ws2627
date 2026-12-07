# Eine Klasse für eine Frage (Question) mit Attribut für Alternativen
#  und index für die richtige Antwort

class Question:
    def __init__(self, question_text: str, answers: list, correct_answer_index: int):
        self.question_text = question_text
        self.answers = answers
        self.correct_answer_index = correct_answer_index

    def is_correct(self, answer_index: int) -> bool:
        return answer_index == self.correct_answer_index

    def is_correct_answer(self, answer: str) -> bool:
        return self.answers[self.correct_answer_index] == answerz


if __name__ == "__main__":
    # Teste die Klasse Question
    q = Question("Wieviel ist 2 + 2?", ["4", "5", "6", "7"], 0)
    print(q.is_correct(0))  # True
    print(q.is_correct(1))  # False
    print(q.is_correct_answer("4"))  # True
    print(q.is_correct_answer("5"))  # False