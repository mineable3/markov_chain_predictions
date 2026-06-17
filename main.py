import string
import random
import numpy as np
import pandas as pd

# python main.py > output.txt
# sed -i -e 's/},/},\n/g' output.txt

if __name__ == "__main__":
    data = list()

    #with open("the_complete_works_of_william_shakespeare.txt", 'r') as f:
    with open("cleaned_moby_dick.txt", 'r') as f:
    #with open("test.txt", 'r') as f:
        raw_text = f.read()

        # Surround all punctuation with spaces so it becomes its own word
        for char in string.punctuation:
            data = raw_text.split(char)
            raw_text = f' {char} '.join(data)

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
            totals[word] = 1
        else:
            totals[word] += 1

        next_word = data[i+1]

        if next_word in frequency_table[word]:
            # Both the current and next word have been seen before
            frequency_table[word][next_word] += 1
        else:
            # The next word is new
            frequency_table[word][next_word] = 1

    print("Creating frequency table: **DONE**")

    # ==================== Probabilities ========================

    for word, tallies in frequency_table.items():
        for next_word, count in tallies.items():
            frequency_table[word][next_word] = round(count / totals[word], 8)

    probabilities = frequency_table

    print("Calculating probabilities: **DONE**")

    # ==================== Generating text ========================

    print('='*20, "START OF GENERATED TEXT", '='*20)

    all_words = list(probabilities.keys())
    word = all_words[int(random.random() * len(all_words))]

    for _ in range(200):
        val = random.random()
        running_total = 0
        i = 0

        # If the random value is less than the threshold
        # for a word, keep that word.
        while val > running_total:
            next_word = list(probabilities[word])[i]

            running_total += list(probabilities[word].values())[i]
            i += 1

        # EOF identifier gets turned into a random word
        if next_word == "EOF":
            next_word = all_words[int(random.random() * len(all_words))]

        if next_word in string.punctuation:
            print('\b' + next_word, end=' ')
        else:
            print(next_word, end=' ')

        word = next_word

    print()
    print('='*20, "END OF GENERATED TEXT", '='*20)
