"""
How to build and use a class:

We're going to take the  dictionaries in the data.py file,
convert each question/answer into an object using the Question class,
and finally append each question object into a list called 'question_bank'.

We end up with a list of several objects that are questions and their answers
which makes it real easy access each question and answer.
"""

from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

# ##########  Imports  ##############
import subprocess
import os


# #########  Functions  ##############
# Clear Screen
def clear_screen():
    """Clear the terminal screen."""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)


# ##########  Variables  ############
question_bank = []
total_correct = 0

# loop through all the questions/answers in the list from 'data.py'
for question in question_data:

    # this coverts each individual question/answer into an object called question_object:
    # REMEMBER:
    #   - creating the Class 'Question' (in the 'question_model.py' file) assigns two attributes, that define the class.
    #   - assigning the variable 'question_object' = the 'Question()' Class, actually creates an object defined by the class,
    #   - in this case, assigning a question and it's answer, to the object 'question_object' as defined by the class 'Question()'.
    question_object = Question(question["text"], question["answer"])

    # now we can add each question object into the list, question_bank[]
    question_bank.append(question_object)
    # and what we end up with is a list full of question/answer objects

quiz = QuizBrain(question_bank)

while not quiz.game_over():
    clear_screen()
    print("12 questions, how many can you get correct?\n")
    total_correct = quiz.next_question()

print(f"\nYou got {total_correct} out of 12 correct.")

# End the app
print("\n\n--  End of Line --\n")
