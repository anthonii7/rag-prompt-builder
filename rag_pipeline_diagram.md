# RAG Pipeline Diagram

```
+---------------------------------------------------------------+
| 1. USER QUESTION INPUT                                        |
|    What happens: the user types a question                    |
|    Technology:   Streamlit (st.chat_input) or a FastAPI route |
+---------------------------------------------------------------+
                |
                |  question text (string)
                v
+---------------------------------------------------------------+
| 2. QUERY EMBEDDING                                            |
|    What happens: the question is turned into a vector         |
|    Technology:   sentence-transformers, all-MiniLM-L6-v2      |
+---------------------------------------------------------------+
                |
                |  query vector (384 numbers)
                v
+---------------------------------------------------------------+
| 3. VECTOR DATABASE RETRIEVAL                                  |
|    What happens: find the chunks closest to the question      |
|    Technology:   ChromaDB, collection.query(n_results=3)      |
+---------------------------------------------------------------+
                |
                |  top chunks + metadata (source file) + distances
                v
+---------------------------------------------------------------+
| 4. PROMPT ASSEMBLY                                            |
|    What happens: combine system prompt + context + question   |
|    Technology:   Python (prompt_builder.py)                   |
+---------------------------------------------------------------+
                |
                |  one full prompt (string)
                v
+---------------------------------------------------------------+
| 5. LLM GENERATION + RESPONSE                                  |
|    What happens: the model writes an answer from the context  |
|    Technology:   an LLM (local with Ollama), returned through |
|                  FastAPI and shown in Streamlit               |
+---------------------------------------------------------------+
                |
                |  answer text with source citations
                v
           shown to the user
```

## What flows between each stage

| From | To | Data |
|---|---|---|
| 1. Input | 2. Embedding | The question as a string |
| 2. Embedding | 3. Retrieval | A vector of 384 numbers |
| 3. Retrieval | 4. Prompt assembly | The top matching chunks, their source files, and distances |
| 4. Prompt assembly | 5. Generation | One prompt string: system rules, labeled context, the question |
| 5. Generation | User | The answer text, citing which sources it used |

Steps 2 and 3 are the same work as the Module 7 semantic search project. Steps 4 and 5 are what RAG adds on top of it.
