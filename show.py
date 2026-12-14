import pickle
import re

sentences = [
    "Dal bych si jedno pivo.",
    "Studenti odevzdali domácí úkol těsně před půlnocí.",
    "Česká zemědělská univerzita leží v Praze na Suchdole.",
    "Vltava protéká Prahou od jihu k severu.",
]

with open("models/tnt.pickle", "rb") as f:
    tagger = pickle.load(f)

for s in sentences:
    print(s)
    for word, tag in tagger.tag(re.findall(r"\w+|[^\w\s]", s)):
        print("   ", word.ljust(15), tag)
    print()
