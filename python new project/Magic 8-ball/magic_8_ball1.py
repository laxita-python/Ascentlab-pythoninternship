import random

answers = [
    "Yes ofcourse",
    "Repeat again",
    "Not true",
    "It is certain"
]

print("Welcome to the Magic 8 Ball!")
print("Ask any yes or no question, or type 'quit' to exit.")

while True:
    user_question = input("Ask your question: ")

    if user_question.strip().lower() == "quit":
        print("Goodbye! Thank you for playing.")
        break

    chosen_answer = random.choice(answers)
    print(chosen_answer + "\n")
