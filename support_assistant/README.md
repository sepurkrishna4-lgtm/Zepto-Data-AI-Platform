# Zepto Support Assistant

Module 3 of the Zepto Data & AI Platform.

This module implements a RAG-based customer support assistant using
Sentence Transformers, ChromaDB, LangGraph, Pydantic, and FastAPI.

The graded baseline runs with MOCK_LLM=1 and does not require any paid LLM API.

## Architecture

8 Zepto Policy Documents
-> Load Documents
-> Create Chunks
-> all-MiniLM-L6-v2 Embeddings
-> ChromaDB
-> User Query
-> LangGraph
-> classify_intent
-> retrieve_and_answer OR direct_answer
-> Pydantic JSON
-> FastAPI POST /ask

## Knowledge Base

The knowledge base contains 8 policy files inside:

support_assistant/docs/

- doc_01.txt - Delivery Policy
- doc_02.txt - Returns and Refunds
- doc_03.txt - Membership Tiers
- doc_04.txt - Order Tracking
- doc_05.txt - Order Cancellation
- doc_06.txt - Damaged or Missing Items
- doc_07.txt - Gift Cards
- doc_08.txt - Customer Support Hours

Each short policy document is treated as one chunk.

## RAG Pipeline

The RAG pipeline is implemented in app/rag.py.

The load_documents() function loads all 8 policy documents.

The embedding model used is:

all-MiniLM-L6-v2

Each policy chunk is converted into a 384-dimensional embedding.

The embeddings are stored in ChromaDB using the collection:

zepto_support_policies

Cosine similarity is used to retrieve the top 3 relevant chunks.

## LangGraph Workflow

The workflow is implemented in app/graph.py.

It uses a TypedDict state and three named nodes:

1. classify_intent
2. retrieve_and_answer
3. direct_answer

Routing:

policy_question -> retrieve_and_answer

general_question -> direct_answer

The retrieve_and_answer node calls the RAG retrieval pipeline.

The direct_answer node returns a deterministic response for general questions.

## MOCK_LLM

MOCK_LLM=1 is the required graded baseline.

In this mode:

- no external LLM API is required
- no API key is required
- embeddings run locally
- ChromaDB retrieval runs normally
- answers are generated deterministically

MOCK_LLM=0 is reserved for an optional real LLM extension.

## Structured Prompt

The structured prompt is stored in:

app/prompts.py

The prompt contains:

- Role
- Context
- Task
- Format
- Length
- Negative constraint
- Few-shot example

The negative constraint prevents the assistant from inventing information
outside the retrieved Zepto policy context.

## Pydantic Schema

Schemas are defined in:

app/schemas.py

The final response format is:

{
  "answer": "string",
  "sources": ["doc_01"],
  "confidence": 1.0
}

confidence must remain between 0 and 1.

## FastAPI

The API is implemented in:

app/main.py

Main endpoint:

POST /ask

Example request:

{
  "query": "How long does a refund take?"
}

Example response:

{
  "answer": "Based on the retrieved context: ...",
  "sources": ["doc_02", "doc_06", "doc_05"],
  "confidence": 1.0
}

## Installation

Run from the repository root:

pip install -r support_assistant/requirements.txt

## Run FastAPI

Linux or macOS:

export MOCK_LLM=1

Windows:

set MOCK_LLM=1

Start the API:

uvicorn support_assistant.app.main:app --host 0.0.0.0 --port 7860

Swagger documentation:

http://127.0.0.1:7860/docs

## Example Questions

Refund question:

How long does a refund take?

Damaged item question:

What should I do if an item arrives damaged?

General question:

Tell me a joke.

## Docker

Build:

docker build -f support_assistant/Dockerfile -t zepto-support-assistant .

Run:

docker run -p 7860:7860 zepto-support-assistant

The Dockerfile uses MOCK_LLM=1 by default.

## Project Structure

support_assistant/
|-- README.md
|-- requirements.txt
|-- Dockerfile
|
|-- docs/
|   |-- doc_01.txt
|   |-- doc_02.txt
|   |-- doc_03.txt
|   |-- doc_04.txt
|   |-- doc_05.txt
|   |-- doc_06.txt
|   |-- doc_07.txt
|   `-- doc_08.txt
|
`-- app/
    |-- __init__.py
    |-- rag.py
    |-- graph.py
    |-- prompts.py
    |-- schemas.py
    `-- main.py

## Pipeline Summary

Ingestion
-> Embeddings
-> ChromaDB
-> Retrieval
-> LangGraph Routing
-> Mock Generation
-> Pydantic Validation
-> FastAPI JSON Response

The required submission uses the fully offline MOCK_LLM=1 baseline.
