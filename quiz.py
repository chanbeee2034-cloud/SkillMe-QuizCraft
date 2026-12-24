import random


def load_questions(path):
    questions = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if "|" not in line:
                continue

            question, answer = line.split("|", 1)

            if question.strip() and answer.strip():
                questions.append({
                    "question": question.strip(),
                    "answer": answer.strip()
                })

    return questions


def ask_question(q):
    print("\n" + q["question"])
    user_answer = input("Your answer: ")

    return user_answer.strip().lower() == q["answer"].strip().lower()


def main():
    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions found!")
        return

    print("\nWelcome to Cybersecurity Quiz!")

    while True:
        random.shuffle(questions)

        print("\nTotal available questions:", len(questions))

        try:
            total = int(input("How many questions do you want to answer? "))

            if total < 1 or total > len(questions):
                print("Please enter a number between 1 and", len(questions))
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

        selected_questions = questions[:total]

        score = 0
        wrong_answers = []

        for q in selected_questions:
            if ask_question(q):
                print("Correct!")
                score += 1
            else:
                print("Wrong!")
                wrong_answers.append(q)

        percentage = (score / total) * 100

        print("\n--- Quiz Results ---")
        print("Score:", score, "/", total)
        print("Percentage:", round(percentage, 2), "%")

        if wrong_answers:
            print("\nWrong Answers Review:")

            for q in wrong_answers:
                print("Question:", q["question"])
                print("Correct Answer:", q["answer"])

        else:
            print("\nAll answers are correct!")

        play_again = input("\nPlay again? (y/n): ").strip().lower()

        if play_again != "y":
            print("\nThank you for playing!")
            break


if __name__ == "__main__":
    main()