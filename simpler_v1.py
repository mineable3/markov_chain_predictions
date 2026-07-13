import random

if __name__ == "__main__":
    data = list()

    #with open("the_complete_works_of_william_shakespeare.txt", 'r') as raw_text:
    with open("cleaned_moby_dick.txt", 'r') as raw_text:
    #with open("test.txt", 'r') as raw_text:
        data = raw_text.read().split()

    print("Reading data file: **DONE**")

    # ==================== Frequency table ========================

    frequency_table = dict()

    for i, word in enumerate(data):
        # The last word of the data
        if i >= len(data) - 1:
            frequency_table[word] = {"EOF": 1}
            break

        # Ensures a dictionary exists for each word we see
        if word not in frequency_table:
            frequency_table[word] = dict()

        next_word = data[i+1]

        if next_word in frequency_table[word]:
            # Both the current and next word have been seen before
            frequency_table[word][next_word] += 1
        else:
            # The next word is new
            frequency_table[word][next_word] = 1

    print("Creating frequency table: **DONE**")

    # ==================== Probabilities ========================

    totals = dict()

    # Counting totals
    for word, tallies in frequency_table.items():
        totals[word] = 0
        for count in tallies.values():
            totals[word] += count

    # Calculating probabilities
    for word, tallies in frequency_table.items():
        for next_word, count in tallies.items():
            frequency_table[word][next_word] = count / totals[word]

    probabilities = frequency_table

    print("Calculating probabilities: **DONE**")

    # ==================== Generating text ========================

    print('='*20, "START OF GENERATED TEXT", '='*20)

    # The number of words to generate
    n = 100000

    all_words = list(probabilities.keys())
    word = all_words[int(random.random() * len(all_words))]

    for _ in range(n):
        val = random.random()
        running_total = 0
        i = 0

        # If the random value is less than the threshold
        # for a word, keep that word.
        while val >= running_total:
            next_word = list(probabilities[word])[i]

            if next_word == "EOF":
                next_word = data[0]

            running_total += list(probabilities[word].values())[i]
            i += 1

        #print(next_word, end=' ')
        print(next_word, end=' ', flush=True)

        word = next_word

    print()
    print('='*20, "END OF GENERATED TEXT", '='*20)

