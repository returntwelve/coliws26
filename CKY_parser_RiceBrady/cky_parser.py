# Brady Rice    Computational Linguistics WS26      Assignment 3: CKY parser

import nltk # version 3.10.4
from nltk import CFG, Tree

class CKYParser:
    def __init__(self, gram: CFG):
        self.gram = gram
        self.gram_cnf = self.gram.chomsky_normal_form()

        self.binary_rules = {}
        self.lexical_rules = {}

        self._derive_rulesets()

        print(f"CKYParser object successfully initialized. CKYParser needs a grammar in Chomsky Normal Form."
              f"The grammar of this parser was successfully converted to CNF: {self.gram_cnf.is_chomsky_normal_form()}\n")

    def _derive_rulesets(self):
        """
        From CNF grammar, derives separate dictionaries for unary (lexical) and binary (non-lexical) rules.
        :return None: Defines the lexical_rules and binary_rules instance attributes
        """
        # in these separate rulesets, lhs will become the daughter and rhs the possible parents
        # makes sifting through them easier, i.e., we know rhs already .
        self.binary_rules = {}
        self.lexical_rules = {}

        for production in self.gram_cnf.productions():
            lhs = production.lhs()
            rhs = production.rhs() # currently, rhs is daughter

            if len(rhs) == 1:
                # setdefault method ensures if key does not have a value initialized to add to, one is made
                self.lexical_rules.setdefault(rhs[0], set()).add(lhs) # indexed rhs is a string key
            elif len(rhs) == 2:
                self.binary_rules.setdefault(rhs, set()).add(lhs) # non-indexed is a tuple key of size 2

    @staticmethod
    def _make_chart(n: int) -> list[list[dict]]:
        """
        Takes a test sentence, and make the corresponding matrix of lists of dicts for its length + 1.
        :param n: The length of list of strings (a sentence) to make a chart from. Pass len(sentence)
        :return a: The matrix chart to be used by _fill_chart()
        """
        if n > 0:
            return [[dict() for j in range(n + 1)] for i in range(n + 1)] # outer for loop is rows, and each row is a list of sets (the columns which go across)
        else:
            raise ValueError("Length of sentence must be more than 0!")

    def _fill_chart(self, w: list[str]):
        """
        Fill a chart for a given sentence with its possible parent phrases from the grammar.
        :param w: List of words (sentence) that informs chart fill
        :return full_chart: Filled chart with phrases
        """
        # in this function, k remains k, but i = row and j = col for visualization purposes
        n = len(w)
        # a = matrix chart output from _make_chart(), a list of n = len(w)+1 lists, each being comprised of n = len(w)+1 sets
        a = self._make_chart(n)

        # gets first diagonal since no splits required for it
        for row, word in enumerate(w):
            for parent in self.lexical_rules.get(word, set()):
                a[row][row + 1][parent] = [word]

        for span in range(2, n+1): # n+1 is matrix length and 2 is because we have already handled the individuals
            for row in range(n - span + 1):
                col = row + span
                # in the case of row 0 and span 2, col will be 2, which would mean split can be at 1 and [0,1], [1,2]
                # product ends up at [0,2]

                for k in range(row + 1, col):
                    for daughter1 in a[row][k]:
                        for daughter2 in a[k][col]:
                            # for a target [row,col] to fill, grab the corresponding value for each combination of phrases in [i,k] and [k,j]
                            for parent in self.binary_rules.get((daughter1, daughter2), set()):
                                if parent not in a[row][col]:
                                    a[row][col][parent] = [] # sets

                                a[row][col][parent].append((k, daughter1, daughter2))
        return a

    def _build_trees(self, a: list[list[dict]], row: int, col: int, parent) -> list[Tree]:
        """
        Based on the filled chart, builds trees for a given sentence using the NLTK Tree object using cartesian products
        :param a: Full CKY chart based on sentence w and gram_cnf instance attribute
        :param row: Row i of the chart
        :param col: Col j of the chart
        :param parent: Specific phrase within the cell [row,col] to trace possible tree structure from
        :return trees: Dictionary of Tree objects for the current sentence
        """
        if parent not in a[row][col]:
            return []

        if col - row == 1:
            # Tree structure for span == 1 should mean subtrees are simply words
            return [Tree(str(parent), [word]) for word in a[row][col][parent]]

        # init
        trees = []

        for k, daughter1, daughter2 in a[row][col][parent]:

            # use function for all daughers
            l_trees = self._build_trees(a, row, k, daughter1)
            r_trees = self._build_trees(a, k, col, daughter2)

            # iterate through all combos
            for left in l_trees:
                for right in r_trees:
                    trees.append(Tree(str(parent), children=[left, right]))

        return trees


    def recognize(self, w: list[str]) -> bool:
        """
        If the current sentence has a Tree with the Sentence phrase (or start symbol(?)) in the lowermost cell, i.e.,
        the root node, then return True. If not present, there is no parse for the sentence, return False.
        :param w: Sentence for which phrases will be recognized
        :return Boolean:
        """
        # should there be a parameter for this function to decide how many trees in the corpus to recognize?
        aw = self._fill_chart(w)
        return self.gram_cnf.start() in aw[0][len(w)] # .start() method from CFG since symbols may differ across grammars.

    def parse(self, w: list[str]) -> list[Tree]:
        """
        Decides on the optimal parse for a given sentence based on the trees created from the grammar.
        :param w: Sentence
        :return trees: for sentence
        """
        a = self._fill_chart(w) # full chart

        return self._build_trees(a, row=0, col=len(w), parent=self.gram_cnf.start())





