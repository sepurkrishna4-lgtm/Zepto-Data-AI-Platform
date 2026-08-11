
"""RAG utilities for the Zepto Support Assistant."""

from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


BASE_DIR = Path(__file__).resolve().parent.parent

DOCS_DIR = BASE_DIR / "docs"

CHROMA_DIR = BASE_DIR / "chroma_db"

COLLECTION_NAME = "zepto_support_policies"

MODEL_NAME = "all-MiniLM-L6-v2"


def load_documents():
    """Load all Zepto policy documents from the docs folder."""

    documents = []

    for file_path in sorted(DOCS_DIR.glob("*.txt")):
        text = file_path.read_text(
            encoding="utf-8"
        ).strip()

        documents.append(
            {
                "document_id": file_path.stem,
                "chunk_id": f"{file_path.stem}_chunk_01",
                "text": text,
            }
        )

    if len(documents) != 8:
        raise ValueError(
            f"Expected 8 documents, found {len(documents)}."
        )

    return documents


def get_embedding_model():
    """Load the local sentence-transformer model."""

    return SentenceTransformer(MODEL_NAME)


def get_chroma_collection():
    """Create or load the persistent ChromaDB collection."""

    client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    return collection


def index_documents():
    """Embed and index all policy documents in ChromaDB."""

    documents = load_documents()

    embedding_model = get_embedding_model()

    collection = get_chroma_collection()

    document_ids = [
        document["chunk_id"]
        for document in documents
    ]

    existing_items = collection.get(
        ids=document_ids
    )

    existing_ids = set(
        existing_items["ids"]
    )

    new_documents = [
        document
        for document in documents
        if document["chunk_id"] not in existing_ids
    ]

    if not new_documents:
        return collection

    texts = [
        document["text"]
        for document in new_documents
    ]

    embeddings = embedding_model.encode(
        texts,
        normalize_embeddings=True,
    )

    collection.add(
        ids=[
            document["chunk_id"]
            for document in new_documents
        ],
        documents=texts,
        metadatas=[
            {
                "document_id":
                document["document_id"]
            }
            for document in new_documents
        ],
        embeddings=embeddings.tolist(),
    )

    return collection


def retrieve_documents(
    query: str,
    top_k: int = 3,
):
    """Retrieve the most relevant policy chunks."""

    collection = index_documents()

    embedding_model = get_embedding_model()

    query_embedding = embedding_model.encode(
        [query],
        normalize_embeddings=True,
    )

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k,
    )

    retrieved_chunks = []

    for index in range(
        len(results["documents"][0])
    ):
        retrieved_chunks.append(
            {
                "chunk_id":
                results["ids"][0][index],

                "document_id":
                results["metadatas"][0][index][
                    "document_id"
                ],

                "text":
                results["documents"][0][index],

                "distance":
                results["distances"][0][index],
            }
        )

    return retrieved_chunks
