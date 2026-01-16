# AI-Powered Semantic Product Search

## Overview
This project implements a semantic search engine for a small product catalog.
Users can search products using natural language instead of exact keywords.

## Design Decisions
- Used SQLite since dataset is small
- FAISS in-memory index for fast similarity search
- Embedded only product descriptions to capture intent
- Avoided over-engineering to keep the system simple and readable

## Tech Stack
- FastAPI
- Sentence Transformers
- FAISS
- SQLite

## How to Run
```bash
./setup.sh

