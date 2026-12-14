I used NLTK to train a part-of-speech tagger for Czech. I used the TnT tagger
with the capitalization option (C=True). It predicts UPOS tags.

Data: UD Czech-PDT (release 2.17) from GitHub. For training I used the file
cs_pdtc-ud-train-ca.conllu (5022 sentences). For testing I used the first 2000
sentences of the test file.

Accuracy on the test data is 93.71%. I think this is good for such a simple
model trained on a small part of the treebank. The baseline that tags every
word as NOUN gets only about 25%.

Words that were in the training data are almost always tagged correctly. The
errors are mostly on unknown words, and there are many of them because Czech
has a lot of word forms. For example "odevzdali" is tagged as SCONJ instead of
VERB, and "Prahou" as NOUN instead of PROPN. Unknown words with a capital
letter at the start of a sentence are sometimes tagged as PROPN. Other common
errors are particles like "i", "také", "jen" tagged as ADV or CCONJ.

Needs nltk 3.10 or newer (older versions tag unknown words as "Unk").
