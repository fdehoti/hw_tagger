import pickle
from data import read_conllu

with open("models/tnt.pickle", "rb") as f:
    tagger = pickle.load(f)

test = read_conllu("data/test.conllu")
print("accuracy: {:.2%}".format(tagger.accuracy(test)))
