# Dataset links

The raw data is not stored in the repository (rule of the project brief).
Download commands are in `README.md`.

| Data | Source | Link |
|---|---|---|
| Quran, Arabic text | quran-json 3.1.2 (jsDelivr CDN) | https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/quran.json |
| Quran, English translation | quran-json 3.1.2 (jsDelivr CDN) | https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/quran_en.json |
| Sahih al-Bukhari | hadith-json (A7med3bdulBaset) | https://raw.githubusercontent.com/A7med3bdulBaset/hadith-json/main/db/by_book/the_9_books/bukhari.json |
| Sahih Muslim | hadith-json (A7med3bdulBaset) | https://raw.githubusercontent.com/A7med3bdulBaset/hadith-json/main/db/by_book/the_9_books/muslim.json |

Used to check the Hadith numbers: https://sunnah.com (the dataset's own numbering
differs from the official numbering, see README.md, "Known limitation").

Download date: [fill in].

Built from these files (by `notebooks/01_build_corpus.ipynb`): `corpus.json`
(7,236 records) and `corpus_norm.json`. Both are rebuilt, not committed.
