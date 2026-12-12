# Quran and Hadith Question Answering (Project 10)

A retrieval-augmented question-answering assistant for the Quran and the Hadith.
It returns the exact verses or Hadiths that answer a question, with their references,
does not interpret and does not give rulings, and refuses with
**"Not found in the provided text."** when the texts do not answer.

- **Course:** LLM Final Projects 2026–2027, Prof. A. Moussaoui, Ferhat Abbas University, Sétif 1
- **Group:** [Group number]
- **Members:** Bouguetaya Maroua, Hireche Khouloud, Moufek Madjeda  (leader: [Group leader])

## How it works

question → ruling filter → language and source detection → BGE-M3 embedding →
Chroma top-5 search → score threshold (refuse if too low) → Llama 3.2 3B via Ollama
with a strict citation prompt → citation check → answer with passages.

Corpus: all 6,236 Quran verses (Arabic and English) and 1,000 Hadiths
(500 Bukhari, 500 Muslim). One verse or one Hadith per chunk.

## Measured results (30 questions, `eval/`)

| Measure | Result |
|---|---|
| Retrieval on 22 answerable questions | hit@1 0.55, hit@5 0.73, MRR 0.63 |
| Final answer cites a correct reference | 12 of 22 |
| Should-refuse questions refused | 8 of 8 |

Not done: human 1–5 judgement and the two baselines (Llama 3 alone, GPT-4o-mini).

## Known limitation

The Hadith numbers in the dataset are the dataset's own sequence, **not** the official
Sunnah.com numbers (for example our Bukhari 2703 is Sunnah.com 2818). Quran references
(surah:verse) are exact. Do not use the Hadith numbers as official citations.

## Installation

Python 3.10+ is needed. A GPU is recommended (Google Colab free GPU works).

```bash
git clone https://github.com/maroua26bgt-ai/quran-hadith-qa.git
cd quran-hadith-qa
pip install -r requirements.txt
```

### 1. Download the raw data (not stored in the repository)

```bash
mkdir -p data
curl -L https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/quran.json -o data/quran_ar.json
curl -L https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/quran_en.json -o data/quran_en.json
curl -L --retry 5 https://raw.githubusercontent.com/A7med3bdulBaset/hadith-json/main/db/by_book/the_9_books/bukhari.json -o data/bukhari.json
curl -L --retry 5 https://raw.githubusercontent.com/A7med3bdulBaset/hadith-json/main/db/by_book/the_9_books/muslim.json -o data/muslim.json
```

### 2. Install the language model

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama serve &            # keep the server running
ollama pull llama3.2:3b   # about 2 GB
```

### 3. Run the notebook

Open `notebooks/01_build_corpus.ipynb` and run the cells in order:
corpus, normalisation, index, search, LLM, evaluation. Run the commands from the
`notebooks/` folder (the notebook uses relative paths such as `../data`).
The indexing cell skips collections that already exist.
The first run downloads BGE-M3 (about 2.3 GB).

On Colab, the first cell clones the repository and changes to `notebooks/`.

## Repository layout

```
notebooks/01_build_corpus.ipynb   corpus, normalisation, index, search, LLM answer, evaluation
src/                              scripts
eval/questions.json               the 30 evaluation questions with ground truth
eval/retrieval_*.csv, end_to_end.csv   measured results
requirements.txt                  dependencies
```

Large files (`data/`, `chroma_db/`) are not committed; rebuild them with the steps above.

## Ethics

The system quotes and cites only. It does not interpret, does not issue religious
rulings (fatwas) and must not replace a qualified scholar.
