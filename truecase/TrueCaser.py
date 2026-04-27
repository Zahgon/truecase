import math
import os
import pickle
import string

import nltk
from nltk.tokenize import word_tokenize
from nltk.tokenize.treebank import TreebankWordDetokenizer


class TrueCaser(object):
    def __init__(self, dist_file_path=None):
        """ Initialize module with default data/english.dist file """
        if dist_file_path is None:
            dist_file_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "data/english.dist")

        with open(dist_file_path, "rb") as distributions_file:
            pickle_dict = pickle.load(distributions_file)
            self.uni_dist = pickle_dict["uni_dist"]
            self.backward_bi_dist = pickle_dict["backward_bi_dist"]
            self.forward_bi_dist = pickle_dict["forward_bi_dist"]
            self.trigram_dist = pickle_dict["trigram_dist"]
            self.word_casing_lookup = pickle_dict["word_casing_lookup"]
        self.detknzr = TreebankWordDetokenizer()

    def get_score(self, prev_token, possible_token, next_token):
        pass

    def first_token_case(self, raw):
        pass

    def get_true_case(self, sentence, out_of_vocabulary_token_option="title"):
        """ Wrapper function for handling untokenized input.
        
        @param sentence: a sentence string to be tokenized
        @param outOfVocabularyTokenOption:
            title: Returns out of vocabulary (OOV) tokens in 'title' format
            lower: Returns OOV tokens in lower case
            as-is: Returns OOV tokens as is
    
        Returns (str): detokenized, truecased version of input sentence 
        """
        pass
        
    def get_true_case_from_tokens(self, tokens, out_of_vocabulary_token_option="title"):
        """ Returns the true case for the passed tokens.
    
        @param tokens: List of tokens in a single sentence
        @param pretokenised: set to true if input is alreay tokenised (e.g. string with whitespace between tokens)
        @param outOfVocabularyTokenOption:
            title: Returns out of vocabulary (OOV) tokens in 'title' format
            lower: Returns OOV tokens in lower case
            as-is: Returns OOV tokens as is
        
        Returns (list[str]): truecased version of input list
        of tokens 
        """
        pass


if __name__ == "__main__":
    dist_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "data/english.dist")

    caser = TrueCaser(dist_file_path)

    while True:
        ip = input("Enter a sentence: ")
        print(caser.get_true_case(ip, "lower"))
