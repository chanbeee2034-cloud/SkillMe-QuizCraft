import json
import random

from models import Question, Deck, QuizSession
from storage import save_progress, load_progress


def load_decks():
    with open("decks.json", "r") as file:
        data = json.load(file)

    decks = {}

    for name, questions in data.items():
        deck = Deck(name)

        for item in questions:
            question = Question(item["question"], item["answer"])
            deck.add_question(question)

        decks[name] = deck

    return decks


def play_quiz(deck, player):
    session = QuizSession(deck)

    questions = deck.show_questions().copy()
    random.shuffle(questions)

    for question in questions:
        print("\n", question.question)

        answer = input("Your answer: ").strip()

        while answer == "":
            print("Answer cannot be empty. Try again.")
            answer = input("Your answer: ").strip()

        correct = question.check_answer(answer)
        session.record_answer(correct)

        if correct:
            print("Correct!")
        else:
            print("Wrong!")
            print("Correct answer:", question.answer)

    print("\n--- Quiz Results ---")
    print("Deck:", deck.name)
    print("Score:", session.score, "/", session.total)
    print("Percentage:", round(session.get_percentage(), 2), "%")

    save_progress(player, deck.name, session.score, session.total)


def view_stats(player):
    progress = load_progress()

    if player not in progress:
        print("No previous records found.")
        return

    data = progress[player]

    print("\n--- Your Statistics ---")
    print("Attempts:", data["attempts"])
    print("Best Score:", data["best_score"])

    print("\nPrevious Results:")

    for result in data["history"]:
        percentage = result.get(
            "percentage",
            round(result["score"] / result["total"] * 100, 2)
        )

        print(
            "Deck:", result.get("deck", "Older attempt"),
            "| Score:", result["score"], "/", result["total"],
            "| Percentage:", percentage, "%"
        )


def main():
    print("===== QUIZCRAFT =====")

    player = input("Enter your name: ").strip()

    while player == "":
        print("Name cannot be empty.")
        player = input("Enter your name: ").strip()

    decks = load_decks()

    while True:
        print("\n1. Play Quiz")
        print("2. View Statistics")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("\nAvailable Decks:")

            deck_names = list(decks.keys())

            for index, name in enumerate(deck_names, start=1):
                print(index, ".", name)

            deck_choice = input("Choose a deck: ").strip()

            if deck_choice.isdigit():
                deck_index = int(deck_choice) - 1

                if 0 <= deck_index < len(deck_names):
                    selected_deck = decks[deck_names[deck_index]]
                    play_quiz(selected_deck, player)
                else:
                    print("Invalid deck choice.")
            else:
                print("Please enter a valid number.")

        elif choice == "2":
            view_stats(player)

        elif choice == "3":
            print("Thank you for using QuizCraft!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()