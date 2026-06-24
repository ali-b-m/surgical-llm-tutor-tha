
import os, warnings, numpy as np, faiss
from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores.faiss import FAISS
from langchain.docstore.document import Document

# Load OPENAI_API_KEY from a local .env file (see .env.example). Never hard-code keys.
load_dotenv()
assert os.getenv("OPENAI_API_KEY"), \
    "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key."

# ------------------------------------------------------------------
# Level 1 (lvl1) = simulator-specific guidance (Tier 2). This source text is
# included in the repository under Hand_Crafted_Guideline/.
# ------------------------------------------------------------------
INDEX_DIR   = "./VectorDatabase5_short/lvl1"
SOURCE_FILE = "./Hand_Crafted_Guideline/Document_consideration_shorten.txt"

warnings.filterwarnings("ignore")
Path(INDEX_DIR).mkdir(parents=True, exist_ok=True)

# 1) load source text -------------------------------------------------------
loader = TextLoader(SOURCE_FILE, encoding="utf-8")
docs   = loader.load()

# 2) chunk ~ 4 000 chars ----------------------------------------------------
splitter = RecursiveCharacterTextSplitter(
    chunk_size   = 4000,
    chunk_overlap= 200,
    separators   = ["\n\n\n\n\n", "\n\n\n\n", "\n\n\n", "\n\n", "\n", ".", " ", ""]
)
chunks = splitter.split_documents(docs)

# 3) force-split any > 15k chars (safety) ----------------------------------
MAX_CH = 15_000
safe_chunks = []
for d in chunks:
    if len(d.page_content) <= MAX_CH:
        safe_chunks.append(d)
    else:
        for i in range(0, len(d.page_content), MAX_CH):
            safe_chunks.append(
                Document(page_content=d.page_content[i:i+MAX_CH], metadata=d.metadata)
            )

# 4) embed in batches of 100 ------------------------------------------------
embedder   = OpenAIEmbeddings()
texts      = [d.page_content for d in safe_chunks]
metas      = [d.metadata      for d in safe_chunks]
embeddings = []

BATCH = 100
for i in range(0, len(texts), BATCH):
    embeddings.extend(embedder.embed_documents(texts[i:i+BATCH]))

# 5) build & save FAISS -----------------------------------------------------
text_embeddings = list(zip(texts, embeddings))
vectorstore     = FAISS.from_embeddings(text_embeddings, embedder, metadatas=metas)
vectorstore.save_local(INDEX_DIR, index_name="index")

print(f"✓ Vector-Database Level 1 built and saved to {INDEX_DIR}")


# ------------------------------------------------------------------
# Level 2 (lvl2) = THA textbook corpus (Tier 3).
#
# NOTE: The Tier-3 source text (THA_Literature.txt) is NOT distributed with this
# repository because it is derived from copyrighted textbooks. To reproduce lvl2,
# obtain the books listed in knowledge/TIER3_SOURCES.md, convert them to a single
# UTF-8 text file (see PDFtoText.py / MergeTexts.py), place it at the SOURCE_FILE
# path below, and re-run this section.
# ------------------------------------------------------------------
INDEX_DIR   = "./VectorDatabase5_short/lvl2"
SOURCE_FILE = "./PDFtoText_out/THA_Literature.txt"   # provide your own (see note above)

if not Path(SOURCE_FILE).exists():
    print(f"⚠ Skipping lvl2: source corpus not found at {SOURCE_FILE}. "
          f"See knowledge/TIER3_SOURCES.md to reconstruct it.")
else:
    warnings.filterwarnings("ignore")
    Path(INDEX_DIR).mkdir(parents=True, exist_ok=True)

    # 1) load source text -------------------------------------------------------
    loader = TextLoader(SOURCE_FILE, encoding="utf-8")
    docs   = loader.load()

    # 2) chunk ~ 4 000 chars ----------------------------------------------------
    splitter = RecursiveCharacterTextSplitter(
        chunk_size   = 4000,
        chunk_overlap= 200,
        separators   = ["\n\n\n\n\n", "\n\n\n\n", "\n\n\n", "\n\n", "\n", ".", " ", ""]
    )
    chunks = splitter.split_documents(docs)

    # 3) force-split any > 15k chars (safety) ----------------------------------
    MAX_CH = 15_000
    safe_chunks = []
    for d in chunks:
        if len(d.page_content) <= MAX_CH:
            safe_chunks.append(d)
        else:
            for i in range(0, len(d.page_content), MAX_CH):
                safe_chunks.append(
                    Document(page_content=d.page_content[i:i+MAX_CH], metadata=d.metadata)
                )

    # 4) embed in batches of 100 ------------------------------------------------
    embedder   = OpenAIEmbeddings()
    texts      = [d.page_content for d in safe_chunks]
    metas      = [d.metadata      for d in safe_chunks]
    embeddings = []

    BATCH = 100
    for i in range(0, len(texts), BATCH):
        embeddings.extend(embedder.embed_documents(texts[i:i+BATCH]))

    # 5) build & save FAISS -----------------------------------------------------
    text_embeddings = list(zip(texts, embeddings))
    vectorstore     = FAISS.from_embeddings(text_embeddings, embedder, metadatas=metas)
    vectorstore.save_local(INDEX_DIR, index_name="index")

    print(f"✓ Vector-Database Level 2/Books built and saved to {INDEX_DIR}")
