import html
import random
import requests


EDUCATION_CATEGORY_ID = 19
API_URL = (
    f"https://opentdb.com/api.php?amount=10&category="
    f"{EDUCATION_CATEGORY_ID}&type=multiple"
)


def fetch_trivia_questions():
    """Fetches trivia questions from the OpenTDB API."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        data = response.json()

        
        if data.get("response_code") == 0:
            return data.get("results", [])
        else:
            print("❌ Error: API did not return any questions.")
            return []
    except requests.exceptions.RequestException as e:
        print(f"❌ Network error fetching data: {e}")
        return []


def run_trivia_game():
    print("=" * 50)
    print(" 🧠 WELCOME TO THE INTERACTIVE TRIVIA AGENT 🧠 ")
    print("=" * 50)
    print("Fetching your questions... Hang tight!\n")

    questions = fetch_trivia_questions()

    if not questions:
        print("Could not start game. Please check your connection or API parameters.")
        return

    score = 0
    total_questions = len(questions)

    for index, q_data in enumerate(questions, start=1):
        question_text = html.unescape(q_data["question"])
        correct_answer = html.unescape(q_data["correct_answer"])
        incorrect_answers = [
            html.unescape(ans) for ans in q_data["incorrect_answers"]
        ]

        
        all_choices = incorrect_answers + [correct_answer]
        random.shuffle(all_choices)

        print(f"\nQuestion {index} of {total_questions}:")
        print(f"👉 {question_text}")
        print("-" * 40)

        
        options_mapping = {}
        labels = ["A", "B", "C", "D"]
        for i, choice in enumerate(all_choices):
            print(f"  [{labels[i]}] {choice}")
            options_mapping[labels[i]] = choice

        
        while True:
            user_input = (
                input("\nYour Answer (A, B, C, or D): ").strip().upper()
            )
            if user_input in labels:
                break
            print("⚠️ Invalid choice. Please type A, B, C, or D.")

        
        selected_answer = options_mapping[user_input]
        if selected_answer == correct_answer:
            print("✅ Correct! Brilliant job.")
            score += 1
        else:
            print(f"❌ Incorrect. The correct answer was: {correct_answer}")

    # Final Score Screen
    print("\n" + "=" * 50)
    print(" 🎉 GAME OVER 🎉 ")
    print(f"Your final score: {score} / {total_questions}")
    percentage = (score / total_questions) * 100
    print(f"Performance Score: {percentage:.1f}%")
    print("=" * 50)


if __name__ == "__main__":
    run_trivia_game()