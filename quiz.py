import sqlite3
from progress import update_progress
from learning import update_learning_analysis

def take_quiz(current_user):
    if not current_user:
        print("\n❌ User not logged in!")
        return

    username = current_user[1]

    print("\n" + "="*45)
    print("               📝 MOCK QUIZ 📝              ")
    print("="*45)

    questions = [
        {
            "question": "What is the capital of India?",
            "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata"],
            "answer": "B"
        },
        {
            "question": "Which gas do plants absorb from atmosphere?",
            "options": ["A. Carbon Dioxide", "B. Oxygen", "C. Nitrogen"],
            "answer": "A"
        }
    ]

    score = 0
    correct_answers = 0
    total_questions = len(questions)

    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}. {q['question']}")
        for opt in q['options']:
            print(opt)

        ans = input("Apna jawab dalo (A/B/C): ").strip().upper()

        if ans == q['answer']:
            print("✅ Sahi Jawab!")
            score += 10
            correct_answers += 1
        else:
            print(f"❌ Galat Jawab! Sahi uttar hai: {q['answer']}")

    print("\n" + "-"*45)
    print(f"🎉 Quiz Complete! Total Score: {score}/{total_questions * 10}")
    print(f"Correct Answers: {correct_answers}/{total_questions}")

    # Progress & AI Learning Analysis Update
    update_progress(username, total_questions, correct_answers, score)
    update_learning_analysis(username, "General", total_questions, correct_answers)

    print("\n📊 Result automatically saved to Progress & AI Learning Analysis!")
    print("="*45)

def start_quiz(current_user=None):
    take_quiz(current_user)

def main(current_user=None):
    take_quiz(current_user)

if __name__ == "__main__":
    test_user = (1, "yash", "pass", "yash@example.com", "SSC")
    take_quiz(test_user)