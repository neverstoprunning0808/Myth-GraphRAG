import os

import tiktoken
from neo4j import GraphDatabase
from openai import OpenAI
from typing import List

# check keys
uri = os.environ.get("NEO4J_URI")
username = os.environ.get("NEO4J_USERNAME")  
password = os.environ.get("NEO4J_PASSWORD")

if not all([uri, username, password]):
    raise ValueError("Missing NEO4J_* environment variables")

# connect neo4j
neo4j_driver = GraphDatabase.driver(
    os.environ.get("NEO4J_URI"),
    auth=(os.environ.get("NEO4J_USERNAME"), os.environ.get("NEO4J_PASSWORD")),
    # notifications_min_severity="OFF"
)

neo4j_driver.verify_connectivity()

# connect Open AI
open_ai_client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
)

# split the whole text into books
def split_into_books(text: str) -> List[str]:
    return (
        text.split("PREFACE TO FIRST EDITION")[2]
        .split("FOOTNOTES")[0]
        .strip()
        .split("\nBOOK")[1:]
    )

# create small chunks from book
# def chunk_text(text, chunk_size, overlap, split_on_whitespace_only=True):
def chunk_text(text, chunk_size, overlap):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start+chunk_size, len(text))
        chunk = text[start:end]
        chunks.append(chunk)
        if end == len(text):
            break
        start = end - overlap

    return chunks


def num_tokens_from_string(string: str, model: str = "gpt-4") -> int:
    """Returns the number of tokens in a text string."""
    encoding = tiktoken.encoding_for_model(model)
    num_tokens = len(encoding.encode(string))
    return num_tokens


def embed(texts, model="text-embedding-3-small"):
    response = open_ai_client.embeddings.create(
        input=texts,
        model=model,
    )
    return list(map(lambda n: n.embedding, response.data))


def chat(messages, model="gpt-4o-mini", temperature=0, config={}):
    response = open_ai_client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=messages,
        **config,
    )
    return response.choices[0].message.content


def tool_choice(messages, model="gpt-4o-mini", temperature=0, tools=[], config={}):
    response = open_ai_client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=messages,
        tools=tools or None,
        **config,
    )
    return response.choices[0].message.tool_calls