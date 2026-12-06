"""
How to build and use a class:

We're going to take the  dictionaries in the data.py file,
convert each question/answer into an object using the Question class,
and finally append each question object into a list called 'question_bank'.

We end up with a list of several objects that are questions and their answers
which makes it real easy access each question and answer.
"""


# - Optional: replace the questions with 12 entries from Open Trivia DB.
# - Generate JSON at https://opentdb.com/api_config.php, copy it into data.py,
# - use the JSON formatter @ https://jsonformatter.org/ to reformat the entries,
# - update the keys used in the Question constructor.


# ##########  Imports  ##############
import subprocess
import os
from question_model import Question
from data import question_data
from quiz_brain import QuizBrain


# #########  Functions  ##############
# Clear Screen
def clear_screen():
    """Clear the terminal screen."""
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True, check=False)

    print("  - - The 12 Question Game - -")
    print("--------------------------------")
    print("\n12 questions, how many can you get correct?\n\n")


# ##########  Variables  ############
question_bank = []

# loop through all the questions/answers in the list from 'data.py'
for question in question_data:

    # this coverts each individual question/answer into an object called question_object:
    # REMEMBER:
    #   - creating the Class 'Question' (in the 'question_model.py' file) assigns two attributes, that define the class.
    #   - assigning the variable 'question_object' = the 'Question()' Class, actually creates an object defined by the class,
    #   - in this case, assigning a question and it's answer, to the object 'question_object' as defined by the class 'Question()'.
    question_object = Question(
        question["question"], question["correct_answer"])

    # now we can add each question object into the list, question_bank[]
    question_bank.append(question_object)
    # and what we end up with is a list full of question/answer objects

quiz = QuizBrain(question_bank)

while not quiz.game_over():
    clear_screen()
    quiz.next_question()

clear_screen()
print("- Game Over -")
print(f"Your final score is {quiz.total_correct}/12")


# End the app
print("\n\n--  End of Line --\n")
