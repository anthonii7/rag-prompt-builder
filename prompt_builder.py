"""Builds the prompt that a RAG system sends to the LLM.

Takes a user question and the chunks returned by retrieval, and puts them
together with a system prompt, labeled context, and citation instructions.
"""

SYSTEM_PROMPT = (
    "You are a helpful AI assistant for students learning AI engineering. "
    "Answer the user's question based ONLY on the context provided below. "
    "If the context doesn't contain enough information to answer, say so. "
    "Do not use outside knowledge. "
    "Keep your response under 150 words."
)

CITATION_INSTRUCTIONS = (
    "After each fact in your answer, cite the source it came from in brackets, "
    "for example [Source: fastapi_notes.md]. Only cite sources listed in the context."
)


def format_context(chunks):
    """Formats retrieved chunks with a source label above each one.

    Each chunk is a dictionary with "text" and "source".
    """
    if not chunks:
        return "No relevant context was found."
    parts = []
    for number, chunk in enumerate(chunks, start=1):
        parts.append(f"[Source: {chunk['source']}] (chunk {number})\n{chunk['text']}")
    return "\n\n".join(parts)


def build_rag_prompt(question, chunks, system_prompt=SYSTEM_PROMPT):
    """Assembles the full RAG prompt from the question and retrieved chunks."""
    question = question.strip()
    if not question:
        raise ValueError("Question cannot be empty.")

    return f"""SYSTEM: {system_prompt}

CONTEXT:
{format_context(chunks)}

INSTRUCTIONS: {CITATION_INSTRUCTIONS}

USER QUESTION: {question}

ANSWER:"""


def estimate_tokens(text):
    """Rough token estimate: about 4 characters per token."""
    return len(text) // 4


def show_prompt(question, chunks):
    """Builds the prompt, prints it, and prints its size."""
    prompt = build_rag_prompt(question, chunks)
    print("=" * 60)
    print(f"Question: {question}")
    print(f"Chunks retrieved: {len(chunks)}")
    print("=" * 60)
    print(prompt)
    print("-" * 60)
    print(f"Characters: {len(prompt)}")
    print(f"Estimated tokens: {estimate_tokens(prompt)}")
    print()
    return prompt


if __name__ == "__main__":
    # Test 1: a FastAPI question with 3 simulated retrieved chunks
    auth_chunks = [
        {
            "source": "fastapi_notes.md",
            "text": "Passwords are hashed with bcrypt before they are saved. At login, the API "
                    "checks the password and returns a JWT that holds the user's id and an "
                    "expiration time.",
        },
        {
            "source": "fastapi_notes.md",
            "text": "The client sends the token in the Authorization header as a Bearer token. "
                    "A dependency decodes it and returns 401 Unauthorized if it is missing, "
                    "expired, or invalid.",
        },
        {
            "source": "rest_api_notes.md",
            "text": "401 Unauthorized means the user is not logged in. 403 Forbidden means they "
                    "are logged in but not allowed to do that action.",
        },
    ]
    show_prompt("How does my API know which user is logged in?", auth_chunks)

    # Test 2: a Streamlit question with 2 different chunks
    streamlit_chunks = [
        {
            "source": "streamlit_notes.md",
            "text": "Streamlit re-runs the whole script every time the user interacts with a "
                    "widget, so normal variables reset on every click.",
        },
        {
            "source": "streamlit_notes.md",
            "text": "st.session_state keeps values between re-runs. Initialize a value once with "
                    "if 'count' not in st.session_state.",
        },
    ]
    show_prompt("Why does my counter go back to zero when I click a button?", streamlit_chunks)

    # Test 3: nothing relevant was retrieved
    show_prompt("What is the capital of France?", [])
