import random

word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ____."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____, no problem! Well, within a couple of days. Maybe a week."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ____ is down again."),
    ("prototype", "It's just an early ____, so please ignore that clicking anywhere crashes it."),
    ]

print("~" * 40)
print()
print()
print("  Welcome to Jargon Jumble!")
print("  A Tech-Themed Word Scramble Game")
print()
print()
print("~" * 40)

ROUNDS = 5
round_num = 1
used = []
score_correct = 0

while round_num <= ROUNDS:
    word, hint = random.choice(word_bank)

    while (word, hint) in used:
        word, hint = random.choice(word_bank)

    used.append((word, hint))

    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters).upper()

    print()
    print(f"Round {round_num}")
    print()
    print(f"Scrambled: {scrambled_word}")
    print()
    user_input = input("Your guess (or 'hint' / 'skip' / 'quit'): ").strip().lower()
    print()

    if user_input == "hint":
        print(f"Hint: {hint}")
        print()
        user_input = input("Your guess ('skip' / 'quit'): ").strip().lower()
        print()

    if user_input == "skip":
        print(f"Skipped! The word was '{word}'")
    elif user_input == word:
        print("Correct")
        score_correct += 1
    elif user_input == "quit":
        print("quitterrrrrrr")
        break
    elif user_input == word:
        print("Correct")
    else:
        print(f"Sorry, the word was {word}")

    round_num += 1

print()
print(f"Final score: {score_correct}/{ROUNDS}")
print()

if score_correct == ROUNDS:
    print("Flawless! All tests passing, zero bugs!")
elif score_correct == ROUNDS - 1:
    print("Near perfect, only one failing test!")
elif score_correct == ROUNDS - 2:
    print("Good effort! The code runs, and that's what counts.")
else:
    print("Have you tried turning it off and on again?")

print()
print("Thank you for playing!")
print()
