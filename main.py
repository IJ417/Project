
import random

print("Hello, welcome to Random Multiplication!")

score = 0
total = 0

while True:
    print("\nEnter your answer or type 'q' to quit.")

    num1 = random.randint(1, 12)
    num2 = random.randint(1, 12)

    print(f"What is {num1} x {num2}?")

    user_input = input("Your answer: ")

    if user_input.lower() == "q":
        break

    try:
        answer = int(user_input)

        result = num1 * num2

        if answer == result:
            print("Correct! Great job!")
            score += 1
        else:
            print(f"Incorrect. The correct answer is {result}.")

        total += 1

    except ValueError:
        print("Invalid input. Please enter a number or 'q' to quit.")

print("\nThanks for playing!")
print(f"Questions answered: {total}")
print(f"Correct answers: {score}")

if total > 0:
    percentage = (score / total) * 100
    print(f"Your score: {percentage:.1f}%")
else:
    print("You didn't answer any questions.")
