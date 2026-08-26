# Project 4: The General Knowledge Quiz
# Batch: 2026 | Powered by DecodeLabs

def start_quiz():
    # Initialize session state for score tracking
    score = 0
    total_questions = 3

    print("=== WELCOME TO THE GENERAL KNOWLEDGE QUIZ ===")
    print("Answer the following questions to test your knowledge!\n")

    # ---------------------------------------------------------
    # QUESTION 1
    # ---------------------------------------------------------
    raw_input1 = input("1. What is the capital of France? ")
    # Input Sanitization (.strip() removes whitespace, .lower() normalizes case)
    clean_input1 = raw_input1.strip().lower()

    if clean_input1 == "paris":
        print("Correct! +1 point.\n")
        score += 1
    else:
        print("Incorrect. The correct answer is Paris.\n")

    # ---------------------------------------------------------
    # QUESTION 2
    # ---------------------------------------------------------
    raw_input2 = input("2. Which programming language is known for a snake logo? ")
    clean_input2 = raw_input2.strip().lower()

    if clean_input2 == "python":
        print("Correct! +1 point.\n")
        score += 1
    else:
        print("Incorrect. The correct answer is Python.\n")

    # ---------------------------------------------------------
    # QUESTION 3
    # ---------------------------------------------------------
    raw_input3 = input("3. What is the largest ocean on Earth? ")
    clean_input3 = raw_input3.strip().lower()

    if clean_input3 == "pacific" or clean_input3 == "pacific ocean":
        print("Correct! +1 point.\n")
        score += 1
    else:
        print("Incorrect. The correct answer is Pacific Ocean.\n")

    # ---------------------------------------------------------
    # FINAL RESULTS (Dynamic F-String Output)
    # ---------------------------------------------------------
    print("=" * 45)
    print(f"QUIZ COMPLETED! Your final score: {score}/{total_questions}")
    
    if score == total_questions:
        print("Excellent! Perfect score!")
    elif score > 0:
        print("Good job! Keep practicing.")
    else:
        print("Better luck next time!")
    print("=" * 45)

if __name__ == "__main__":
    start_quiz()