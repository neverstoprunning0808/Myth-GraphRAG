from src import embed, chat
import chromadb
from typing import Any
from chromadb.api.models.Collection import Collection

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="gutenberg_book"
)


def vector_emb_retrieve(query: str, collection: Collection = collection, top_k:int=5):

    query_embedding = embed(query)

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    return results["documents"][0]


def rag(query:str, collection: Collection = collection):
    docs = vector_emb_retrieve(collection=collection, query=query)

    context = "\n\n".join(docs)

    prompt = f"""
        Use only the context below to answer the question.

        Context:
        {context}

        Question:
        {query}

        Answer:
    """

    response = chat(
        messages = [
            {'role': 'user', 'content': prompt}
        ]
    )

    return response