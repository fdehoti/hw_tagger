def read_conllu(path):
    sents, sent = [], []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            if sent:
                sents.append(sent)
            sent = []
        elif not line.startswith("#"):
            cols = line.split("\t")
            if cols[0].isdigit():
                sent.append((cols[1], cols[3]))
    if sent:
        sents.append(sent)
    return sents
