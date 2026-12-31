# Brady Rice    Compling WS26   Assignment 1    random text generation

# goal is to create a text generating function based on the code given and create some samples based on the Jungle Book. Ideas
# for this are limiting the length with a while loop, deciding how to manage seen contexts, etc

# can look into other files I've written, makes it cleaner
from ngram import BasicNgram
from zipf import clean

def generate_text(ngram, length=100, start_index=0):
    """Generate"""
    contexts = [context for context in ngram.contexts() if "<$>" not in context]
    if not contexts:
        raise ValueError("The corpus is too short")

    # select different initial contexts for samples, can't go outside list with modulo
    context = contexts[start_index % len(contexts)]
    #new list
    generated = []

    # until it's at the specified length
    while len(generated) < length:
        # restart from something you know since it might find an impossible context
        if context not in ngram:
            context = contexts[(start_index + len(generated)) % len(contexts)]

        #probability to gen next word
        next_word = ngram[context].generate()

        # these are not necessary
        if next_word not in ("<$>", "</$>"):
            generated.append(next_word)
        # advance context
        context = context[1:] + (next_word,)
    # make it a string
    return " ".join(generated)

def main():
    corpus = "junglebook.txt"
    words = clean({corpus: []})[corpus]

    if len(words) < 4:
        raise ValueError("The corpus must contain at least four words.")

    output = []
    for n in (2, 3, 4):
        ngram = BasicNgram(n, words)
        #formatting for pleasant viewing
        output.append("\n=== n = " + str(n) + " ===")

        # makes 3 samples per length
        for sample in range(3):
            output.append("\nSample " + str(sample + 1) + ":")
            output.append(generate_text(ngram, length=100, start_index=sample))

    result = "\n".join(output)
    print(result)

    #write a file for documentation
    with open("generated_samples.txt", "w", encoding="utf-8") as file:
        file.write(result + "\n")

# problem is that the graphs still show up since the file is called to run
if __name__ == "__main__":
    main()
