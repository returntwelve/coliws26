# Brady Rice    CoLi WS26   Assignment 3    file to run for requested outputs
import nltk
from nltk import CFG, Tree
from cky_parser import CKYParser


def main():
    #using atis
    with open("atis-grammar-original.cfg", "r", encoding="utf-8") as f:
        grammar = CFG.fromstring(f.read())

    parser = CKYParser(grammar)

    s = nltk.data.load("grammars/large_grammars/atis_sentences.txt")
    sentences = nltk.parse.util.extract_test_sentences(s)

    correct = 0
    example_sentence: list[str] | None = None
    example_trees: list[Tree] = []

    #write to output file
    with open("parsing_results.txt", "w", encoding="utf-8") as f:

        for sentence, expected_parses in sentences:
            trees = parser.parse(sentence)
            actual_parses = len(trees)

            f.write(f"{' '.join(sentence)}\t{actual_parses}\n")

            #are counts the same
            if actual_parses == expected_parses:
                correct += 1

            #look for a sentence with 2-5 parses
            if (example_sentence is None
                    and 2 <= actual_parses <= 5
                    and actual_parses == expected_parses):

                example_sentence = sentence
                example_trees = trees

    #print
    print(f"Correct parse counts: {correct}/{len(sentences)}")
    print(f"Accuracy: {correct / len(sentences):.2%}")

    #draw trees
    if example_sentence is not None:
        print(f"\nExample sentence: {' '.join(example_sentence)}")
        print(f"Number of parses: {len(example_trees)}")

        for i, tree in enumerate(example_trees, start=1):
            print(f"\nParse tree {i} of {len(example_trees)}:")
            tree.draw()

    else:
        print("No suitable example sentence found.")


if __name__ == "__main__":
    main()