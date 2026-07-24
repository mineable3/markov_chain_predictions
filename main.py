import string
import random
import numpy as np
import textwrap

rng = np.random.default_rng()

if __name__ == "__main__":

    # The number of words to generate
    NUM_OF_WORDS = 500

    # The text to emulate the sound of
    TRAINING_TEXT = "cleaned_moby_dick.txt" 

    data = list()

    with open(TRAINING_TEXT, 'r') as f:
        raw_text = f.read()

        # Surround all punctuation with spaces so it becomes its own word
        for char in string.punctuation:
            raw_text = raw_text.replace(char, f" {char} ")

        data = raw_text.split()

    print("Reading data file: **DONE**")

    # ==================== Frequency table ========================

    frequency_table = dict()
    totals = dict()

    for i, word in enumerate(data):
        # The last word of the data gets an EOF identifier
        if i >= len(data) - 1:
            frequency_table[word]["EOF"] = 1
            totals[word] += 1
            break

        # Ensures a dictionary exists for each word we see
        if word not in frequency_table:
            frequency_table[word] = dict()
            totals[word] = 0

        next_word = data[i+1]

        if next_word in frequency_table[word]:
            # Both the current and next word have been seen before
            frequency_table[word][next_word] += 1
        else:
            # The next word is new
            frequency_table[word][next_word] = 1

        totals[word] += 1

    print("Creating frequency table: **DONE**")

    # ==================== Probabilities ========================

    for word, tallies in frequency_table.items():
        for next_word, count in tallies.items():
            frequency_table[word][next_word] = count / totals[word]

    probabilities = frequency_table

    print("Calculating probabilities: **DONE**")

    # ==================== Generating text ========================

    print('='*20, "START OF GENERATED TEXT", '='*20)

    output = list()
    all_words = np.array(list(probabilities.keys()))
    word = all_words[int(rng.random() * all_words.size)]

    possible_next_words = dict()
    next_word_probabilities = dict()

    for _ in range(NUM_OF_WORDS):
        val = rng.random()
        running_total = 0
        i = 0

        # memoization for next word
        if word not in possible_next_words:
            possible_next_words[word] = np.array(list(probabilities[word]))
        if word not in next_word_probabilities:
            next_word_probabilities[word] = np.array(list(probabilities[word].values()))

        next_word = rng.choice(possible_next_words[word], p=next_word_probabilities[word])

        # EOF identifier gets turned into a random word
        if next_word == "EOF":
            next_word = all_words[0]

        if next_word in string.punctuation and len(output):
            output.pop()
        output.append(next_word)
        output.append(' ')
        #print(next_word, end=' ')

        word = next_word

    with open(f"out/{TRAINING_TEXT}", 'w') as f:
        f.write('\n'.join(textwrap.wrap(''.join(output), width=80)) + '\n')

    print('='*20, "END OF GENERATED TEXT", '='*20)

