# mm-rag — Multimodalny RAG

System RAG wyszukujący w bazie wiedzy złożonej z tekstu i obrazów. Zapytanie
(tekst lub obraz) trafia do backendu, ten znajduje najtrafniejsze fragmenty
w bazie wektorowej i generuje odpowiedź przez LLM.

Sercem projektu jest porównanie strategii embeddingu multimodalnego. Każda
strategia to wymienny plugin za wspólnym interfejsem `EmbeddingStrategy`,
a ten sam korpus jest indeksowany każdą z nich do osobnych tabel — dzięki temu
porównanie jest uczciwe i powtarzalne. CLIP i SigLIP to single-vector (cosinus),
ColPali to multi-vector late interaction (MaxSim). Jakość retrieval mierzą
metryki Recall@k, MRR@10 i nDCG@10, liczone zanim do gry wejdzie LLM.

## Tech stack

| | |
|---|---|
| Backend | Python 3.13, FastAPI + uvicorn (async) |
| Baza wektorowa | PostgreSQL 18 + pgvector (HNSW / MaxSim) |
| ORM | SQLAlchemy 2.0 (async) + Alembic |
| Embeddingi | CLIP, SigLIP, ColPali — PyTorch + transformers, lokalnie na GPU |
| Generacja | Claude / OpenAI API (wymienny provider) |
| Ewaluacja | ranx (Recall@k, MRR, nDCG, testy istotności) |
| Tooling | uv, ruff, mypy (strict), pytest, pre-commit, Docker, GitHub Actions |
