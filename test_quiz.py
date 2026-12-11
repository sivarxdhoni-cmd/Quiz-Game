
"""Quiz Game"""
import json
import random
from pathlib import Path

HERE = Path(__file__).parent
QUESTIONS_FILE = HERE / "questions.json"
HIGH_SCORE_FILE = HERE / "high_score.txt"


def load_questions(path=QUESTIONS_FILE):
    questions = json.loads(Path(path).read_text(encoding="utf-8"))

    for q in questions:
        if len(q["options"]) < 2:
            raise ValueError("A question must have at least 2 options")
        if q["answer"] not in q["options"]:
            raise ValueError("Answer must be one of the options")

    return questions


def check_answer(question, choice):
    if choice < 1 or choice > len(question["options"]):
        return False
    return question["options"][choice - 1] == question["answer"]


def percentage(correct, total):
    if total == 0:
        return 0
    return round((correct / total) * 100)


def load_high_score(path=HIGH_SCORE_FILE):
    try:
        return int(Path(path).read_text(encoding="utf-8").strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score, path=HIGH_SCORE_FILE):
    Path(path).write_text(str(score), encoding="utf-8")


def ask_choice(count):
    while True:
        try:
            choice = int(input("Your answer: "))
            if 1 <= choice <= count:
                return choice
            print(f"Enter a number between 1 and {count}.")
        except ValueError:
            print("Please enter a valid number.")


def run_quiz(questions):
    questions = list(questions)
    random.shuffle(questions)
    correct = 0

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}: {q['question']}")

        for j, option in enumerate(q["options"], 1):
            print(f"{j}. {option}")

        choice = ask_choice(len(q["options"]))

        if check_answer(q, choice):
            print("Correct!")
            correct += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}")

    return correct


def main():
    questions = load_questions()
    high_score = load_high_score()

    print("\n===== QUIZ GAME =====")
    print(f"Previous high score: {high_score}/{len(questions)}")

    correct = run_quiz(questions)
    total = len(questions)
    score_percentage = percentage(correct, total)

    print("\n===== GAME RESULT =====")
    print(f"Your score: {correct}/{total}")
    print(f"Percentage: {score_percentage}%")

    if correct > high_score:
        print("Congratulations! New High Score!")
        save_high_score(correct)
    else:
        print("Good game! Try again to beat your high score.")


if __name__ == "__main__":
    main()
