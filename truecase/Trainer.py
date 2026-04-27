import pickle

import nltk


class Trainer:
    def __init__(self):
        self.uni_dist = nltk.FreqDist()
        self.backward_bi_dist = nltk.FreqDist()
        self.forward_bi_dist = nltk.FreqDist()
        self.trigram_dist = nltk.FreqDist()
        self.word_casing_lookup = {}

    def __function_one(self, sentence, word, word_idx, word_lower):
        pass

    def __function_two(self, sentence, word, word_idx):
        pass

    def get_unigram_casing_stats(self, corpus):
        pass

    def train(self, corpus):
        # first pass to get unigram and casing statistics
        pass

    def save_to_file(self, file_path):
        pass

    @staticmethod
    def get_casing(word):
        """ Returns the casing of a word """
        pass

    def check_sentence_sanity(self, sentence):
        """ Checks the sanity of the sentence.
        If the sentence is for example all uppercase, it is rejected """
        pass


if __name__ == "__main__":
    corpus = (nltk.corpus.brown.sents() + nltk.corpus.reuters.sents() +
              nltk.corpus.semcor.sents() + nltk.corpus.conll2000.sents() +
              nltk.corpus.state_union.sents())

    trainer = Trainer()
    trainer.train(corpus)

    trainer.save_to_file("data/english.dist")
