# Brady Rice    Compling WS26   Assignment 1    Zipf's Law

import matplotlib.pyplot as plt
import re

# initial ideas:
# get rid of all numbers, whitespace, leave periods and end of sentence punctuation
# get rid of all words in parentheses or brackets

lit = {"junglebook.txt": [],
       "SETIMES.bg-tr.bg": [],
       "SETIMES.bg-tr.tr": []
       }

def clean(textdict: dict):
    """
    Takes a dictionary with text files as its keys and tokenizes its text, removing parentheticals,
    commas, numbers, and quotation marks, while preserving end punctuation, hyphens, and apostrophes
    (for contractions and posession in English). Output is the input dictionary with items as lists
    of tokens, which can be used for text processing.
    """
    # potentially have a second parameter for regex cleaning settings of other languages?
    for x in textdict.keys():
        with open(x, mode='r', encoding='utf-8') as temp:
            lines = temp.readlines()
        for line in lines:
            if not re.fullmatch(r"\s*", line):
                # cut out newlines at the end
                line = re.sub(r"\r?\n", "", line)
                # cut all material between brackets or parentheses
                line = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", line)
                # strip unnecessary punctuation
                line = re.sub(r"""[-_,":;]""", " ", line)
                # strip apostrophes that are outside of words
                line = re.sub(r"(?<!\w)'|'(?!\w)", "", line)
                # create end of sentence and beginning of sentence tokens
                line = re.sub(r"(?<=\w)[.!?](?= [A-Z])", " <eos> <bos>", line)
                # delete periods
                line = re.sub(r"\.", "", line)
                # make lowercase
                line = line.lower().split()
                for word in line:
                    textdict[x].append(word) # put line into dict's list item as separate strings
    return textdict

def frequentize(cleandict: dict):
    """
    Takes a dictionary of tokenized list-form corpora (items) and associated text file names (keys),
    gets counts for all tokens in a given list item and returns a dictionary with the title of the
    corpus as a key and a dictionary of token : frequency pairs as its items.
    """
    # create new output dict, use input keys
    countsdict = {key: {} for key in cleandict}
    # for loop read dictionary items - tokenized corpora
    for key, tokenlist in cleandict.items():
        tempcounts = {}
        for token in tokenlist:
            # count number of times a token happens by adding to a dictionary with a check if it's there
            if token not in tempcounts.keys():
                tempcounts[token] = 1
            else:
                tempcounts[token] += 1
        # must be ordered by counts in some way, highest to lowest, to make graphing easy
        countsdict[key] = dict(sorted(tempcounts.items(), key=lambda x: x[1], reverse=True))
    return countsdict

def plot_frequencies(freqlist: dict):
    """
    Takes one dictionary and uses matplotlib to output a simple x,y frequency plot where x is
    rank within a set of tokens and y is count.
    """
    # for item in list, plot the x by the value of the index within the list, and the y by the
    # [1] index within the item - a nested for loop may be necessary
    # loop through each corpus and its dictionary of token frequencies
    for corpus, freqs in freqlist.items():
        # get frequencies in descending order (already sorted by frequentize)
        y = list(freqs.values())

        # rank of each token, starting at 1
        x = list(range(1, len(y) + 1))

        # plot with linear axes
        plt.figure()
        plt.plot(x, y)
        plt.title(f"Token Frequencies: {corpus} (Linear)")
        plt.xlabel("Rank in Frequency List")
        plt.ylabel("Frequency")
        plt.show()

        # plot with logarithmic axes
        plt.figure()
        plt.loglog(x, y)
        plt.title(f"Token Frequencies: {corpus} (Log-Log)")
        plt.xlabel("Rank in Frequency List (log)")
        plt.ylabel("Frequency (log)")
        plt.show()

new = clean(lit)
# print(new.get("junglebook.txt"))

frequencies = frequentize(new)

plot_frequencies(frequencies)