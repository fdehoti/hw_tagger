URL = https://raw.githubusercontent.com/UniversalDependencies/UD_Czech-PDT/r2.17

readme:
	@cat README.txt

download:
	mkdir -p data
	curl -sL $(URL)/cs_pdtc-ud-train-ca.conllu -o data/train.conllu
	curl -sL $(URL)/cs_pdtc-ud-test.conllu 2>/dev/null | awk '{print} /^$$/ {if (++n == 2000) exit}' > data/test.conllu

models/tnt.pickle:
	python3 train.py

train: models/tnt.pickle

eval: models/tnt.pickle
	python3 eval.py

show: models/tnt.pickle
	python3 show.py

.PHONY: readme download train eval show
