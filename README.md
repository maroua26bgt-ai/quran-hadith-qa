# Quran and Hadith QA (RAG)

## Current state
- Corpus: 6236 Quran verses + 500 Bukhari + 500 Muslim Hadiths (Arabic + English): data/corpus_norm.json
- Normalization done (text_norm, arabic_norm)
- Index done (BGE-M3 + ChromaDB) in chroma_db/: quran_en, quran_ar (6236), hadith_en, hadith_ar (1000)
- Search with automatic quran/hadith/both detection works (notebooks/01_build_corpus.ipynb)

## Start here
1. pip install -r requirements.txt
2. jupyter lab, open notebooks/01_build_corpus.ipynb
3. Run: normalization functions cell, then the cell defining corpus/client/model, then the search and router cell, then the question loop.
   Do NOT re-run the indexing cell (it takes hours). The first run downloads BGE-M3 (about 2.3 GB).

## Known issues
- Hadith numbers are the dataset's own, not the standard Sunnah.com numbers.
- English Hadith retrieval is weak (short fragments in the data). Fix in progress.
- Arabic Hadith text starts with the chain of narrators.

## Next steps
- Per-collection refusal thresholds
- Ollama (Llama 3) with citation and refusal prompt
- Gradio interface
- 30 test questions and metrics
