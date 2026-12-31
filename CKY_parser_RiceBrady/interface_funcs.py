# Brady Rice    Computational Linguistics WS26  Assignment 3    Interface functions

# provides user interface for recognizing and parsing sentences given a CKYParser object instance and
# a grammar. Can ask user to put grammar into CNF, how many sentences in their corpus they would like to recognize and parse,
# and provide printed trees if they wish.

import nltk # version 3.10.4
from nltk import CFG, Tree
from nltk.tokenize import word_tokenize
from ast import literal_eval # makes a text file able to be read as python text, so brackets [] can show up as a list format when read

from cky_parser import CKYParser

def load_grammar() -> CFG:
    """
    This function loads the grammar via user input, so that any grammar that can be converted to CNF may be loaded. Can select ATIS
    grammar in this function.
    :return grammar: The grammar in CFG format for the CKYParser object to use
    """
    while True:
        filename = input("Enter grammar filename (or 'atis' for the ATIS grammar): ").strip()

        try:
            if filename.lower() == "atis":
                return nltk.data.load("grammars/large_grammars/atis.cfg")

            with open(filename, "r", encoding="utf-8") as f:
                grammar = CFG.fromstring(f.read())

            return grammar

        except LookupError:
            print("ATIS Grammar not found in NLTK data.")

        except FileNotFoundError: # file must be in directory
            print("Grammar file not found. Try again.")

        except ValueError as e:
            print(f"Invalid grammar: {e}")

def load_sentences() -> list[tuple[list[str], int | None]]:
    """
    The structure of this function essentially allows the user to enter a list of sentences in the format provided in ATIS, select the ATIS
    grammar itself, but also any list of tokenized or untokenized strings in a text file. Converts to the format that ATIS is in, and expected
    parses are None if not provided
    :return: List of 2-tuples, each containing a list of string tokens and an int of expected parses
    """

    while True:
        filename = input("Enter sentences filename (or 'atis' for the ATIS corpus): ").strip()

        try:
            if filename.lower() == "atis":
                s = nltk.data.load("grammars/large_grammars/atis_sentences.txt")
                return nltk.parse.util.extract_test_sentences(s)

            with open(filename, "r", encoding="utf-8") as f:
                data = literal_eval(f.read())

            if not isinstance(data, list):
                raise ValueError("Expected a list of sentences.")

            sentences = []

            # item is whatever is given in the list, and in our case we want a list of string tokens and an int of expected parses in a 2-tuple
            for item in data:
                expected_parses = None

                # check for spot for count by tuple length
                if isinstance(item, tuple):
                    if len(item) != 2:
                        raise ValueError("Invalid tuple format.")

                    sentence, expected_parses = item

                    if type(expected_parses) is not int or expected_parses < 0: #parses must be int and 0 or more
                        raise ValueError("Invalid parse count.")
                else:
                    sentence = item

                # strings can be entered in a list format in a text file, so tokenize if this is the case
                if isinstance(sentence, str):
                    sentence = word_tokenize(sentence, preserve_line=True) #we're already using nltk so just makes sense

                # validate sentence being a list of strings
                if not isinstance(sentence, list) or not all(isinstance(word, str) for word in sentence):
                    raise ValueError("Invalid sentence format.")

                #append correct values to new list
                sentences.append((sentence, expected_parses))

            return sentences

        except LookupError:
            print("ATIS corpus not found in NLTK data.")

        except FileNotFoundError:
            print("File not found.")

        except (ValueError, SyntaxError) as e:
            print(f"Invalid sentence format: {e}")

def get_sentence_count(remaining: int) -> int:
    """
    Helper function for obtaining a valid number of sentences from the user. Useful for the parse, recognize, and print
    :param remaining: Number of sentences available for the requested operation
    :return: Number of sentences selected by the user
    """
    while True:
        try:
            number = int(input(f"How many sentences? ({remaining} available): "))

            if 1 <= number <= remaining:
                return number

            print(f"Please enter a number between 1 and {remaining}.")

        except ValueError:
            print("Please enter an integer.")

def recognize_sentences(parser: CKYParser, sentences: list[tuple[list[str], int | None]]) -> list[tuple[list[str], int | None]]:
    """
    This function is a helper for the recognize method and storing the successfully recognized sentences.
    :param parser: Initialized CKYParser instance
    :param sentences: List of tuples of the type returned in load_sentences()
    :return recognized: List of successfully recognized sentences and their number of expected parses, if not None
    """
    recognized = []

    for sentence, expected_parses in sentences:
        result = parser.recognize(sentence)

        print(f"\nSentence: {' '.join(sentence)}")
        print(f"Recognized: {result}")

        # as we know, expected parses may be none based on input format
        if expected_parses is not None:
            print(f"Expected recognition: {expected_parses > 0}")
            print(f"Correct recognition: {result == (expected_parses > 0)}")

        if result:
            # append tuple to list of same format as input
            recognized.append((sentence, expected_parses))

    print(f"\nRecognized {len(recognized)} of {len(sentences)} sentences.") # for user's info

    return recognized


def parse_sentences(parser: CKYParser, sentences: list[tuple[list[str], int | None]]) -> list[tuple[list[str], list[Tree]]]:
    """
    This helper function calls the parser function from the CKYParser class and presents its results to the user in a manner
    that supports further action with the corpus.
    :param parser: Initialized CKYParser instance
    :param sentences: List of tuples of the type returned in load_sentences()
    :return results: List of tuples with each sentence and its trees
    """
    results = []

    for sentence, expected_parses in sentences: #format of sentences input
        trees = parser.parse(sentence)

        print(f"\nSentence: {' '.join(sentence)}")
        print(f"Number of parses: {len(trees)}")

        if expected_parses is not None:
            print(f"Expected parses: {expected_parses}")
            print(f"Correct count: {len(trees) == expected_parses}")

        results.append((sentence, trees))

    return results

def print_parse_trees(parsed_sentences: list[tuple[list[str], list[Tree]]], max_trees: int | None = None) -> None:
    """
    Helper function for printing parse trees when the user wishes.
    :param parsed_sentences: List of all sentences parsed so far in the session.
    :param max_trees: Maximum trees per sentence that can be printed (set by user)
    :return None: Prints trees
    """
    for sentence, trees in parsed_sentences:
        print(f"\nSentence: {' '.join(sentence)}")

        if not trees:
            print("No parse trees available.")

        for i, tree in enumerate(trees[:max_trees], start=1):
            print(f"\nParse tree {i} of {len(trees)}:")
            tree.pretty_print()
