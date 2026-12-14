import os
import pickle
from nltk.tag import tnt
from data import read_conllu

train = read_conllu("data/train.conllu")
tagger = tnt.TnT(C=True)
tagger.train(train)

os.makedirs("models", exist_ok=True)
with open("models/tnt.pickle", "wb") as f:
    pickle.dump(tagger, f)
print("trained on", len(train), "sentences")
