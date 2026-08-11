# Zepto Data & AI Platform

Capstone Project for the Certificate Program in Artificial Intelligence
and Machine Learning.

This repository implements one connected Data Engineering, Machine Learning,
and GenAI platform inspired by a real-world quick-commerce workflow.

## Project Overview

The platform contains three modules:

1. Data Engineering Pipeline - data_pipeline
2. Analytics and Machine Learning Pipeline - analytics
3. GenAI Support Assistant - support_assistant

Together, these modules demonstrate data collection, cleaning, storage,
analysis, machine learning, retrieval-augmented generation, and API serving.

## Repository Structure

Zepto-Data-AI-Platform/

README.md

data_pipeline/
    Data Engineering Pipeline

analytics/
    Analytics and Machine Learning Pipeline

support_assistant/
    GenAI RAG Support Assistant

## Module 1 - Data Engineering Pipeline

Folder:

data_pipeline/

Module 1 builds a complete data engineering workflow using book catalogue data.

Main stages:

- Web scraping
- Raw data collection
- Data cleaning
- Data transformation
- GBP to INR price conversion
- Relational database design
- SQLite storage
- SQL analysis
- Pandas analysis
- SQL vs Pandas result comparison

The pipeline creates normalized categories and books tables and demonstrates
how raw web data can be converted into structured analytical data.

For detailed instructions, see:

data_pipeline/README.md

## Module 2 - Analytics and Machine Learning

Folder:

analytics/

Module 2 demonstrates an end-to-end analytics and machine learning workflow.

Main stages:

- Dataset loading
- Exploratory Data Analysis
- Data cleaning
- Feature preparation
- Classification
- Regression
- Model evaluation
- Scikit-learn pipelines
- Model persistence

Important notebooks:

analytics/01_eda.ipynb

analytics/02_modeling.ipynb

The trained best-model pipeline is stored as:

analytics/best_model_pipeline.joblib

For detailed instructions, see:

analytics/README.md

## Module 3 - GenAI Support Assistant

Folder:

support_assistant/

Module 3 implements a Retrieval-Augmented Generation support assistant
for answering questions about Zepto policies.

Technologies:

- Sentence Transformers
- all-MiniLM-L6-v2
- ChromaDB
- LangGraph
- Pydantic
- FastAPI
- Uvicorn
- Docker

The knowledge base contains 8 policy documents covering:

- Delivery
- Returns and refunds
- Membership
- Order tracking
- Cancellation
- Damaged or missing items
- Gift cards
- Customer support hours

The graded baseline uses:

MOCK_LLM=1

This allows deterministic offline execution without requiring an external
LLM API key.

For detailed instructions, see:

support_assistant/README.md

## Requirements

Recommended environment:

- Python 3.10 or later
- Google Colab or local Python environment
- Git
- GitHub
- SQLite
- Docker for Module 3 container testing

Python dependencies differ by module.

Module-specific requirements and installation instructions are documented
inside each module README.

## Installation

Clone the repository:

git clone https://github.com/sepurkrishna4-lgtm/Zepto-Data-AI-Platform.git

Enter the repository:

cd Zepto-Data-AI-Platform

For Module 3 dependencies:

pip install -r support_assistant/requirements.txt

Module 1 and Module 2 notebooks can be opened and executed in Google Colab.

## How to Run Module 1

Open the notebooks/files inside:

data_pipeline/

Run the data pipeline in order to:

1. collect the source data
2. clean and transform the data
3. create the SQLite database
4. execute SQL analysis
5. compare SQL results with Pandas results

See data_pipeline/README.md for detailed instructions.

## How to Run Module 2

Open Google Colab.

Run:

analytics/01_eda.ipynb

first.

Then run:

analytics/02_modeling.ipynb

The first notebook performs exploratory analysis and preparation.

The second notebook trains and evaluates machine learning models and creates
the reusable model pipeline.

See analytics/README.md for detailed instructions.

## How to Run Module 3

Install dependencies:

pip install -r support_assistant/requirements.txt

Set the graded mock mode.

Linux or macOS:

export MOCK_LLM=1

Windows Command Prompt:

set MOCK_LLM=1

Start FastAPI:

uvicorn support_assistant.app.main:app --host 0.0.0.0 --port 7860

The main endpoint is:

POST /ask

Example request:

{
  "query": "How long does a refund take?"
}

The API returns:

- answer
- sources
- confidence

Detailed Module 3 documentation is available in:

support_assistant/README.md

## Docker - Module 3

Build the image from the repository root:

docker build -f support_assistant/Dockerfile -t zepto-support-assistant .

Run the container:

docker run -p 7860:7860 zepto-support-assistant

The FastAPI application is served on port 7860.

## Design Decisions

### Modular Repository

The project uses one repository with three separate modules.

This keeps Data Engineering, Machine Learning, and GenAI responsibilities
separated while still presenting them as one complete AI/ML platform.

### SQLite for Data Engineering

SQLite provides a lightweight relational database that is easy to reproduce
locally and demonstrates relational schema design and SQL analysis.

### Scikit-learn Pipeline

The analytics module uses reusable machine learning pipelines so preprocessing
and model execution can be performed consistently.

### Local Embeddings

Module 3 uses the open-source all-MiniLM-L6-v2 Sentence Transformer model.

This avoids dependence on a paid embedding API and allows local execution.

### ChromaDB

ChromaDB is used as the vector database for semantic retrieval of relevant
Zepto policy documents.

### LangGraph

LangGraph controls the support-assistant workflow.

Queries are classified and conditionally routed either to retrieval and
answer generation or to a direct response.

### Pydantic

Pydantic validates API input and output structures.

The final response contains answer, sources, and confidence.

### FastAPI

FastAPI exposes the support assistant through a POST /ask endpoint.

This demonstrates how an AI workflow can be integrated into another
application or service.

### MOCK_LLM Baseline

MOCK_LLM=1 is used as the deterministic graded baseline.

It requires no external LLM API, API key, signup, or paid service.

## End-to-End Architecture

Module 1:

Web Data
-> Scraping
-> Cleaning
-> Transformation
-> SQLite
-> SQL/Pandas Analysis

Module 2:

Dataset
-> EDA
-> Preprocessing
-> Machine Learning
-> Evaluation
-> Saved Model Pipeline

Module 3:

Policy Documents
-> Chunking
-> Embeddings
-> ChromaDB
-> LangGraph
-> Retrieval
-> Mock Generation
-> Pydantic
-> FastAPI

## Git Workflow

Development is performed using feature branches.

The project uses commits and Pull Requests to merge completed work into
the main branch.

Examples include feature branches for the data pipeline, analytics pipeline,
and support assistant.

This workflow keeps development changes separate from the stable main branch.

## Project Goal

The goal of this capstone is to demonstrate an end-to-end AI/ML engineering
workflow covering:

Data Engineering
-> Data Analytics
-> Machine Learning
-> GenAI / RAG
-> API Deployment

All three modules are maintained inside this single public GitHub repository.
