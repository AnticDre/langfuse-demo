"""
Langfuse Demo - Populates your self-hosted Langfuse with sample data.
Uses Langfuse SDK v4 API (context managers).
"""
from dotenv import load_dotenv
load_dotenv()

import random
from langfuse import Langfuse

langfuse = Langfuse()

# Verify connection
langfuse.auth_check()
print("Langfuse auth OK!\n")

# --- 1. Simple Q&A traces ---
print("Creating simple Q&A traces...")

questions = [
    ("What is Python?", "Python is a high-level, interpreted programming language known for its readability and versatility."),
    ("Explain Docker in one sentence.", "Docker is a platform that packages applications into lightweight, portable containers."),
    ("What is a REST API?", "A REST API is an interface that follows HTTP conventions to allow systems to communicate over the web."),
    ("What is machine learning?", "Machine learning is a subset of AI where systems learn patterns from data to make predictions."),
    ("Explain microservices.", "Microservices is an architecture where an application is built as small, independent services."),
]

for question, answer in questions:
    with langfuse.start_as_current_observation(
        name="simple-qa",
        as_type="span",
        input={"question": question},
        metadata={"source": "demo", "model": "gpt-4o-mock"},
    ) as trace_span:
        with langfuse.start_as_current_observation(
            name="llm-response",
            as_type="generation",
            model="gpt-4o",
            input=[{"role": "user", "content": question}],
            output=answer,
            usage_details={"input": random.randint(10, 50), "output": random.randint(20, 80)},
            metadata={"temperature": 0.7},
        ):
            pass
        trace_span.update(output={"answer": answer})
    print(f"  Traced: {question[:40]}...")


# --- 2. RAG pipeline traces ---
print("\nCreating RAG pipeline traces...")

rag_queries = [
    {
        "query": "How do I deploy a Flask app to production?",
        "docs": [
            "Flask Deployment Guide: Use Gunicorn as WSGI server with Nginx as reverse proxy.",
            "Docker Flask: Containerize with a Dockerfile using python:3.11-slim base image.",
        ],
        "answer": "To deploy Flask: 1) Use Gunicorn as WSGI server, 2) Nginx as reverse proxy, 3) Optionally containerize with Docker.",
    },
    {
        "query": "What are best practices for error handling in Python?",
        "docs": [
            "Use specific exception types rather than bare except clauses.",
            "Implement logging alongside exception handling for debugging.",
        ],
        "answer": "Catch specific exceptions, use try/except/finally, log errors with the logging module, create custom exception classes.",
    },
    {
        "query": "How does garbage collection work in Python?",
        "docs": [
            "Python uses reference counting as primary GC mechanism.",
            "Cyclic garbage collector handles reference cycles.",
        ],
        "answer": "Python uses reference counting plus a cyclic garbage collector to handle circular references.",
    },
]

for item in rag_queries:
    with langfuse.start_as_current_observation(
        name="rag-pipeline",
        as_type="span",
        input={"query": item["query"]},
        metadata={"pipeline": "rag-v1"},
    ) as rag_span:
        # Step 1: Embedding
        with langfuse.start_as_current_observation(
            name="embedding",
            as_type="embedding",
            model="text-embedding-3-small",
            input={"text": item["query"]},
            output={"vector_length": 1536},
        ):
            pass

        # Step 2: Retrieval
        with langfuse.start_as_current_observation(
            name="retrieval",
            as_type="retriever",
            input={"query_vector": "[0.01, -0.03, ...]", "top_k": 3},
            output={"documents": item["docs"], "count": len(item["docs"])},
            metadata={"index": "knowledge-base"},
        ):
            pass

        # Step 3: LLM Generation
        context = "\n".join(item["docs"])
        with langfuse.start_as_current_observation(
            name="llm-answer",
            as_type="generation",
            model="gpt-4o",
            input=[
                {"role": "system", "content": f"Answer using this context:\n{context}"},
                {"role": "user", "content": item["query"]},
            ],
            output=item["answer"],
            usage_details={"input": random.randint(100, 300), "output": random.randint(50, 150)},
            metadata={"temperature": 0.3},
        ):
            pass

        rag_span.update(output={"answer": item["answer"]})
    print(f"  Traced RAG: {item['query'][:40]}...")


# --- 3. Scored traces ---
print("\nCreating scored traces...")

scored_items = [
    {"q": "What is 2+2?", "a": "4", "quality": 1.0, "relevance": 1.0, "faithfulness": 1.0},
    {"q": "Explain quantum computing", "a": "It uses qubits.", "quality": 0.4, "relevance": 0.7, "faithfulness": 0.5},
    {"q": "Write a Python hello world", "a": "print('Hello, World!')", "quality": 1.0, "relevance": 1.0, "faithfulness": 1.0},
    {"q": "What causes rain?", "a": "Water evaporates, forms clouds, falls as precipitation.", "quality": 0.9, "relevance": 0.95, "faithfulness": 0.9},
    {"q": "Explain relativity", "a": "Things go fast.", "quality": 0.2, "relevance": 0.3, "faithfulness": 0.2},
]

for item in scored_items:
    with langfuse.start_as_current_observation(
        name="scored-qa",
        as_type="span",
        input={"question": item["q"]},
        metadata={"source": "demo"},
    ) as scored_span:
        with langfuse.start_as_current_observation(
            name="llm-response",
            as_type="generation",
            model="gpt-4o",
            input=[{"role": "user", "content": item["q"]}],
            output=item["a"],
            usage_details={"input": random.randint(10, 40), "output": random.randint(5, 60)},
        ):
            pass
        scored_span.update(output={"answer": item["a"]})

    # Score the trace
    langfuse.create_score(name="quality", value=item["quality"], trace_id=scored_span.trace_id, comment="Overall answer quality")
    langfuse.create_score(name="relevance", value=item["relevance"], trace_id=scored_span.trace_id, comment="How relevant to the question")
    langfuse.create_score(name="faithfulness", value=item["faithfulness"], trace_id=scored_span.trace_id, comment="Factual accuracy")
    print(f"  Scored: {item['q'][:40]}... (quality={item['quality']})")


# --- 4. Dataset with test cases ---
print("\nCreating evaluation dataset...")

langfuse.create_dataset(
    name="qa-golden-set",
    description="Golden test set for QA evaluation demo",
    metadata={"version": "1.0", "created_by": "demo"},
)

dataset_items = [
    {"input": {"question": "What is the capital of France?"}, "expected_output": "Paris"},
    {"input": {"question": "Who wrote Romeo and Juliet?"}, "expected_output": "William Shakespeare"},
    {"input": {"question": "What is the speed of light?"}, "expected_output": "Approximately 299,792 km/s"},
    {"input": {"question": "What language is Django written in?"}, "expected_output": "Python"},
    {"input": {"question": "What year did World War II end?"}, "expected_output": "1945"},
]

for di in dataset_items:
    langfuse.create_dataset_item(
        dataset_name="qa-golden-set",
        input=di["input"],
        expected_output=di["expected_output"],
        metadata={"source": "manual-curation"},
    )
    print(f"  Added: {di['input']['question']}")

# Flush
print("\nFlushing to Langfuse...")
langfuse.flush()
print("Done! Open http://localhost:3000 to see traces, scores, and datasets.")
