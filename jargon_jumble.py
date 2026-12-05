import random

words = ["vibe", "chill", "bussin" ]

selected_word = random.choice(words)

break_out = list(selected_word)

random.shuffle(break_out)

scrambled = "".join(break_out)

print(scrambled)
