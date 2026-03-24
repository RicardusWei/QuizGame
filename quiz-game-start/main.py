import data
from question_model import Question
from quiz_brain import QuizBrain

question_bank = []

for question in data.question_data:
    question_bank.append(Question(question["text"], question["answer"]))

QuizBrain(question_bank)