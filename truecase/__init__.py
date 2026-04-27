from functools import lru_cache
from .Trainer import Trainer
from .TrueCaser import TrueCaser

__version__ = "0.0.14"


@lru_cache(maxsize=1)
def get_truecaser():
    pass


def get_true_case(sentence, out_of_vocabulary_token_option="title"):
    pass
