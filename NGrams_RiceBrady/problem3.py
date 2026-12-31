# Brady Rice    Compling WS26   Assignment 1    Statistical dependence (problem 3)

#pmi, or pointwise mutual information, provides an association strength for two words in a corpus
# it compares the joint probability of two successive words to their combined relative frequencies
# if positive, it means the two words happen more often than expected, and vice versa for negative

import numpy as np
from zipf import clean, frequentize


def get_pmi(words, frequencies):
    """
    words = list of tokens
    frequencies = dict of corpora and their words, frequencies

    Calculates PMI for consecutive word pairs. No word that occurs fewer than 10 times.
    Returns a dictionary of word pairs and their PMI values, sorted from highest to lowest.
    """
    # get total words
    N = len(words)
    # only words that occur at least 10 times
    valid_words = {word for word, count in frequencies.items() if count >= 10}

    #init pair dict
    pair_counts = {}
    # for loop over range and index x word and x-1 word
    for i in range(len(words) - 1):
        w1 = words[i]
        w2 = words[i + 1]

        # check if words are both seen over 10 times, refer to previous list comprehension
        if w1 in valid_words and w2 in valid_words:
            pair = (w1, w2)

            # add and increment counts
            if pair not in pair_counts:
                pair_counts[pair] = 1
            else:
                pair_counts[pair] += 1

    #convert into numpy arrays!
    pairs = list(pair_counts.keys())
    counts = np.array(list(pair_counts.values()))

    # for each pair, get word frequencies using the array
    counts_w1 = np.array([frequencies[w1] for w1, w2 in pairs])
    counts_w2 = np.array([frequencies[w2] for w1, w2 in pairs])

    # calculate PMI for all pairs at the same time
    pmi = np.log((counts * N) / (counts_w1 * counts_w2))
    # sort PMI values - high-low
    sorted_indices = np.argsort(pmi)[::-1]

    # put sorted pairs and their PMI values into new dict
    pmi_values = {pairs[i]: pmi[i] for i in sorted_indices}
    return pmi_values


def main():
    corpus = "junglebook.txt"
    words = clean({corpus: []})[corpus]
    frequencies = frequentize({corpus: words})[corpus]

    pmi_values = get_pmi(words, frequencies)

    #convert dict to list to choose highest and lowest values
    sorted_pairs = list(pmi_values.items())

    print("20 HIGHEST PMI PAIRS\n")

    for pair, pmi in sorted_pairs[:20]:
        print(pair, ":", round(float(pmi), 4))

    print("\n20 LOWEST PMI PAIRS\n")

    for pair, pmi in reversed(sorted_pairs[-20:]):
        print(pair, ":", round(float(pmi), 4))

    #append PMI vals to the ngram samples file
    with open("generated_samples.txt", "a", encoding="utf-8") as file:
        file.write("\n=== PMI RESULTS ===\n")
        file.write("\n20 HIGHEST PMI PAIRS\n\n")

        for pair, pmi in sorted_pairs[:20]:
            file.write(str(pair) + " : " + str(round(float(pmi), 4)) + "\n")

        file.write("\n20 LOWEST PMI PAIRS\n\n")

        for pair, pmi in reversed(sorted_pairs[-20:]):
            file.write(str(pair) + " : " + str(round(float(pmi), 4)) + "\n")


if __name__ == "__main__":
    main()
