import time

def ask_ai(question):
    try:
        # Check if question is empty
        if not question.strip():
            return "Please enter your question."

        print("AI is thinking...")
        time.sleep(1)

        answer = "AI Response for: " + question
        return answer

    except Exception as e:
        return "Something went wrong. Please try again."

def ai_doubt_solver():
    print("\n" + "="*45)
    print("         🤖 AI DOUBT SOLVER 🤖         ")
    print("="*45)
    
    question = input("Apna doubt / sawal poocho (ya 'exit' likho): ").strip()
    
    if question.lower() == 'exit':
        return

    response = ask_ai(question)
    print(f"\n💡 AI: {response}")

if __name__ == "__main__":
    ai_doubt_solver()