import json
import re
import time
from collections import Counter
from pathlib import Path

import pandas as pd
import requests

corpus = pd.read_csv("")
texts = ldc["Text"].dropna().astype(str).tolist()

# Simple tokenization to extract words in Devanagari script

def simple_tokenize(text):
    tokens = re.findall(r'[\u0900-\u097F]+', text)
    return tokens

counter = Counter()
for text in texts:
    counter.update(simple_tokenize(text))

freqs = counter.most_common()
print(freqs[:10])

# Defining a function to call UDPipe API for processing text

def udpipe_process(text, model="marathi-ufal-ud-2.17-251125"):
    url = "https://lindat.mff.cuni.cz/services/udpipe/api/process"
    payload = {
        "model": model,
        "tokenizer": "",
        "tagger": "",
        "parser": "",
        "data": text,
    }
    r = requests.post(url, data=payload, timeout=120)
    r.raise_for_status()
    return r.json()["result"]

# Convert CoNLL-U formatted text to a DataFrame

def conllu_to_df(conllu_text):
    rows = []
    sent_id = 0

    for line in conllu_text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("# sent_id"):
            sent_id += 1
            continue
        if line.startswith("#"):
            continue

        parts = line.split("\t")
        if len(parts) != 10:
            continue
        if "-" in parts[0] or "." in parts[0]:
            continue

        rows.append({
            "sentence_id": sent_id,
            "id": int(parts[0]),
            "form": parts[1],
            "lemma": parts[2],
            "upos": parts[3],
            "xpos": parts[4],
            "feats": parts[5],
            "head": parts[6],
            "deprel": parts[7],
        })

    return pd.DataFrame(rows), sent_id

# Process documents incrementally.

target_sentences = 2500
start_doc = 0
total_sentence_count = 0
parsed_docs = []

for doc_id in range(start_doc, len(texts)):
    text = texts[doc_id]
    try:
        conllu = udpipe_process(text)
        df, doc_sentence_count = conllu_to_df(conllu)
        df["doc_id"] = doc_id
        parsed_docs.append(df)

        total_sentence_count += doc_sentence_count

        if doc_id % 10 == 0:
            print(f"Processed doc {doc_id}, total sentences: {total_sentence_count}")

        time.sleep(0.5)

        if total_sentence_count >= target_sentences:
            print(f"Reached {total_sentence_count} sentences at doc {doc_id}")
            break

    except Exception as e:
        print(f"Error on doc {doc_id}: {e}")

parsed_df = pd.concat(parsed_docs, ignore_index=True)
parsed_df.to_csv("batch.csv", index=False)

last_doc_id = parsed_docs[-1]["doc_id"].max()
next_start_doc = int(last_doc_id) + 1
print(f"Next batch starts at doc {next_start_doc}")

# Combine and clean multiple batch files

files = [] # insert batches if reproducing the data

combined_df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
combined_df = combined_df[combined_df["upos"] != "PUNCT"].copy()
combined_df.to_csv("combined_no_punct.csv", index=False)