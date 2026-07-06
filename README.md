# HydrAI — Multilingual RAG Pipeline (ML Module)

The AI/ML backend I built for **[HydrAI](https://github.com/AnaKhandelwal/HydrAI)**, an
AI-powered groundwater intelligence platform for India. This module powers the natural-language
chatbot: it lets farmers, NGOs, and policymakers ask questions about groundwater in their own
language and get answers grounded in real government (CGWB + state) datasets.

> This is my contribution to a team project. The full application (React frontend, FastAPI
> backend, dashboards) lives in the team repo: **[AnaKhandelwal/HydrAI](https://github.com/AnaKhandelwal/HydrAI)**.
> 🔗 Live demo: [hydra-ai-blond.vercel.app](https://hydra-ai-blond.vercel.app)

## What it does

- **Retrieval-Augmented Generation (RAG)** over groundwater assessment data stored in Supabase,
  built with LlamaIndex and OpenAI embeddings.
- **Multilingual queries** — users can ask in Hindi, Tamil, Malayalam, English, or code-mixed
  text. The pipeline detects the language, enhances the query for retrieval, answers from the
  data, and formats the response back in the user's language.
- **Domain-aware translation** — technical terms (aquifer, borewell, water table), district/state
  names, and numeric data (rainfall in mm, extraction %) are preserved exactly, so translation
  never distorts the underlying facts.

## How it works

```
User query (any language)
   │
   ▼
detect_language()               ← identify the source language
   │
   ▼
enhance_query_for_retrieval()   ← translate → English + expand with groundwater terms
   │
   ▼
query_index()                   ← RAG over Supabase data (LlamaIndex vector index)
   │
   ▼
format_response_for_language()  ← translate answer back, keeping numbers/names intact
```

## Project structure

| File | Role |
|------|------|
| `rag_pipeline.py` | Builds the vector index from Supabase and runs RAG queries |
| `multilingual_pipeline.py` | Language detection, query enhancement, and context-preserving translation |
| `supabase_fetch.py` | Fetches documents from Supabase tables |
| `main_llm.py` | CLI entry point for testing multilingual queries |
| `app.py` | App interface |

## Tech stack

Python · LlamaIndex · OpenAI (GPT-4o-mini + embeddings) · Supabase

## Getting started

```bash
# 1. Clone
git clone https://github.com/AvanthikaHegde/HydrAI-ML.git
cd HydrAI-ML

# 2. Set up environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install llama-index openai supabase python-dotenv

# 3. Configure secrets — copy .env.example to .env and fill in your keys
cp .env.example .env

# 4. Run
python main_llm.py
```

### Environment variables

See `.env.example`. You'll need an `OPENAI_API_KEY` plus your Supabase URL and key.

## Example queries

```
"I want to drill a borewell. How much is the ground water level in Guntur?"
"केरल में salinity क्या है?"
"கோயம்புத்தூரில் மழை அளவு எவ்வளவு"
```

## Author

**Avanthika Hegde** — ML / RAG pipeline
Part of the HydrAI team ([team repo](https://github.com/AnaKhandelwal/HydrAI)).
