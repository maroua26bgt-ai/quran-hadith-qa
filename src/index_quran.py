import json
import chromadb
from sentence_transformers import SentenceTransformer

corpus = json.load(open("data/corpus.json", encoding="utf-8"))
quran = [r for r in corpus if r["source"].lower() == "quran"]
print(len(quran), "verses to index", flush=True)

model = SentenceTransformer("BAAI/bge-m3")
client = chromadb.PersistentClient(path="chroma_db")
col = client.get_or_create_collection("quran", metadata={"hnsw:space": "cosine"})

B = 32
for i in range(0, len(quran), B):
    batch = quran[i:i + B]
    emb = model.encode([r["text"] for r in batch], normalize_embeddings=True).tolist()
    col.upsert(
        ids=[r["ref"] for r in batch],
        embeddings=emb,
        documents=[r["text"] for r in batch],
        metadatas=[{"ref": r["ref"]} for r in batch],
    )
    print(f"{i + len(batch)}/{len(quran)}", flush=True)
print("DONE", flush=True)
