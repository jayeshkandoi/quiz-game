import random

# ------------------ OOP CLASS ------------------
class Question:
    def __init__(self, q, options, ans):
        self.q = q
        self.options = options
        self.ans = ans

    def ask(self):
        print("\n" + self.q)
        for opt in self.options:
            print(opt)

        answer = input("Enter answer: ").upper()

        if answer == self.ans:
            return True
        else:
            return False


# ------------------ FILE HANDLING ------------------
def save_score(score):
    with open("score.txt", "a") as f:
        f.write(str(score) + "\n")


def show_high_score():
    try:
        with open("score.txt", "r") as f:
            scores = [int(line.strip()) for line in f]
            print("Highest Score:", max(scores))
    except:
        print("No scores yet")


# ------------------ QUIZ LOGIC ------------------
def play_quiz():
    questions = [
        Question("Capital of India?", ["A. Delhi", "B. Mumbai", "C. Kolkata"], "A"),
        Question("2 + 2 = ?", ["A. 3", "B. 4", "C. 5"], "B"),
        Question("Python is a?", ["A. Snake", "B. Programming Language", "C. Car"], "B"),
        Question("Sun rises from?", ["A. West", "B. East", "C. North"], "B")
    ]

    random.shuffle(questions)   # random order

    score = 0

    for q in questions:
        if q.ask():
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    print("\nYour Score:", score)

    save_score(score)


# ------------------ MAIN MENU ------------------
while True:
    print("\n--- QUIZ GAME ---")
    print("1. Play Quiz")
    print("2. Show High Score")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        play_quiz()
    elif choice == "2":
        show_high_score()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")