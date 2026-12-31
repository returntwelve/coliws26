# Brady Rice    Computational Linguistics WS26      Assignment 3: CKY Parser    Main file

#import from parser file and user interface file
from cky_parser import CKYParser
from interface_funcs import (
    load_grammar,
    load_sentences,
    get_sentence_count,
    recognize_sentences,
    parse_sentences,
    print_parse_trees
)

def main():

    print("\nWelcome to the CKY Parser interface!\n\n"
          "created by Brady Rice for CoLi WS26\n\n")

    grammar = load_grammar()
    parser: CKYParser = CKYParser(grammar) # name of object instance referenced in helper functions will be "parser"
    sentences = load_sentences()

    # session temp initials, so that they can be used across menu operations
    recognized_sentences = []
    parsed_sentences = []
    corpus_position = 0

    while True:
        print("\n-----Main Menu")
        print("1. Recognize sentences")
        print("2. Parse previously recognized sentences")
        print("3. Print previously generated parse trees")
        print("4. Exit")

        choice = input("Enter your choice: ").strip() # avoid whitespace

        # recognize sentences
        if choice == "1":
            # initialize remaining sentences based on corpus position updated after every main menu operation
            remaining = len(sentences) - corpus_position

            if remaining == 0:
                print("No remaining sentences.")
                continue

            number = get_sentence_count(remaining) #pass number into slice below for subset of corpus

            batch = sentences[corpus_position:corpus_position + number]

            recognized_sentences = recognize_sentences(parser, batch) # pass the slice of sentences with parser
            corpus_position += len(batch) #advance the pos

            # reset parsing results when a new batch is recognized
            parsed_sentences = []

        # parse sentences
        elif choice == "2":
            if not recognized_sentences:
                print("No previously recognized sentences.")
                continue

            if parsed_sentences:
                print("These sentences have already been parsed.")
                continue

            parsed_sentences = parse_sentences(parser, recognized_sentences)

        # print sentences' parse trees
        elif choice == "3":
            if not parsed_sentences:
                print("No sentences have been parsed yet.")
                continue

            # need number of parsed sentences, not number from recognized
            number = get_sentence_count(len(parsed_sentences))

            while True:
                try:
                    max_trees = int(input("Maximum number of trees per sentence (0 for all): "))

                    if max_trees < 0:
                        print("Please enter a non-negative integer.")
                        continue
                    break

                except ValueError:
                    print("Please enter an integer.")

            if max_trees == 0:
                max_trees = None

            print_parse_trees(parsed_sentences[:number], max_trees)

        elif choice == "4":
            print("Exiting CKY parser.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()