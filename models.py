class Question:
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer

    def check_answer(self, user_answer):
        return user_answer.strip().lower() == self.answer.strip().lower()
class Deck:
    def __init__(self, name):
        self.name = name
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def show_questions(self):
        return self.questions
class QuizSession:
    def __init__(self, deck):
        self.deck = deck
        self.score = 0
        self.total = 0

    def record_answer(self, correct):
        self.total += 1

        if correct:
            self.score += 1

    def get_percentage(self):
        if self.total == 0:
            return 0

        return (self.score / self.total) * 100