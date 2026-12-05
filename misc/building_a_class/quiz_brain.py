class QuizBrain:
    """Initialize attributes for:
    \n- the starting question number
    \n- the list of question objects
    """

    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list

    def game_over(self):
        """Checks if there are any questions left
        \nReturns True or False"""
        return self.question_number == len(self.question_list)

    def next_question(self):
        """Displays the next question and asks for input (True/False).
        \nIncrements the question number"""
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        input(f"Q.{self.question_number}) {current_question.question} (True/False): ")
