import random

# Word lists
easy_words = ["apple", "banana", "cherry", "noob", "pro", "easy"]
medium_words = ["elephant", "bador", "child", "grill", "wood", "curious"]
hard_words = ["python", "byebye", "youll", "tata", "challenge"]

print("Welcome To The Word Guess Game!")
print("Choose Level: Easy | Medium | Hard")

# Take difficulty input
level = input("Enter the difficulty level: ").lower()

# Choose word based on level
if level == "easy":
    secret = random.choice(easy_words)
elif level == "medium":
    secret = random.choice(medium_words)
elif level == "hard":
    secret = random.choice(hard_words)
else:
    print("Invalid choice! Defaulting to Easy mode.")
    secret = random.choice(easy_words)

attempt = 0
print("\nGuess the secret word!")

# Game loop
while True:
    guess = input("Enter your guess: ").lower()
    attempt += 1

    if guess == secret:
        print(f"🎉 Congratulations! You guessed the word in {attempt} attempts.")
        break

    # Generate hint
    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    print("Hint:", hint)

print("Game Over 👋")
