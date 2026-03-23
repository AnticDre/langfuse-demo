"""
Langfuse Demo - 500 traces bulk generation.
"""
from dotenv import load_dotenv
load_dotenv()

import random
from langfuse import Langfuse

langfuse = Langfuse()
langfuse.auth_check()
print("Auth OK. Generating 500 traces...\n")

qa_pairs = [
    ("What is Python?", "Python is a high-level, interpreted programming language."),
    ("Explain Docker containers.", "Docker containers package applications with dependencies into isolated units."),
    ("What is a REST API?", "A REST API uses HTTP methods to interact with resources via URLs."),
    ("What is machine learning?", "ML is a subset of AI where systems learn patterns from data."),
    ("Explain microservices.", "Microservices split an app into small, independently deployable services."),
    ("What is Kubernetes?", "Kubernetes orchestrates containerized workloads across clusters."),
    ("What is SQL injection?", "SQL injection inserts malicious SQL into application queries."),
    ("What is a neural network?", "A neural network is layers of interconnected nodes that learn patterns."),
    ("Explain TCP vs UDP.", "TCP is reliable and ordered; UDP is faster but unreliable."),
    ("What is Git?", "Git is a distributed version control system for tracking code changes."),
    ("What is a hash table?", "A hash table maps keys to values using a hash function for O(1) lookups."),
    ("Explain OAuth 2.0.", "OAuth 2.0 is an authorization framework using tokens for delegated access."),
    ("What is CORS?", "CORS allows servers to specify who can access resources cross-origin."),
    ("What is a load balancer?", "A load balancer distributes traffic across multiple servers."),
    ("Explain CAP theorem.", "CAP: distributed systems can guarantee only 2 of consistency, availability, partition tolerance."),
    ("What is WebSocket?", "WebSocket provides full-duplex communication over a single TCP connection."),
    ("Explain ACID properties.", "ACID: Atomic, Consistent, Isolated, Durable database transactions."),
    ("What is CI/CD?", "CI/CD automates building, testing, and deploying code changes."),
    ("What is a CDN?", "A CDN caches content at edge locations to reduce latency globally."),
    ("Explain GraphQL vs REST.", "GraphQL lets clients request exactly the data they need; REST uses fixed endpoints."),
    ("What is Redis?", "Redis is an in-memory key-value store for caching and messaging."),
    ("What is a JWT?", "A JWT is a signed token containing claims for stateless authentication."),
    ("Explain event-driven architecture.", "EDA uses events to trigger and communicate between decoupled services."),
    ("What is a reverse proxy?", "A reverse proxy sits in front of servers, forwarding client requests."),
    ("What is DNS?", "DNS translates domain names to IP addresses."),
    ("Explain the OSI model.", "The OSI model has 7 layers from physical to application for networking."),
    ("What is NoSQL?", "NoSQL databases store data in non-tabular formats like documents or key-value."),
    ("What is TLS/SSL?", "TLS encrypts data in transit between client and server."),
    ("Explain eventual consistency.", "Eventual consistency means all replicas converge to the same state over time."),
    ("What is a message queue?", "A message queue decouples producers and consumers with async messaging."),
    ("What is serverless?", "Serverless lets you run code without managing servers; pay per execution."),
    ("What is rate limiting?", "Rate limiting restricts requests a client can make in a time window."),
    ("What is database sharding?", "Sharding splits a database across machines by partitioning data."),
    ("What is gRPC?", "gRPC is a high-performance RPC framework using Protocol Buffers and HTTP/2."),
    ("What is observability?", "Observability is understanding system state through logs, metrics, and traces."),
    ("What is a feature flag?", "Feature flags toggle functionality without deploying new code."),
    ("What is an ORM?", "An ORM maps database tables to objects, abstracting raw SQL."),
    ("Explain idempotency.", "An idempotent operation gives the same result no matter how many times it runs."),
    ("What is a deadlock?", "A deadlock: two processes each wait for the other to release a resource."),
    ("What is the pub/sub pattern?", "Pub/sub decouples publishers from subscribers using a message broker."),
    ("What is IaC?", "Infrastructure as Code manages infra through code files, not manual config."),
    ("What is a data pipeline?", "A data pipeline automates ETL between systems."),
    ("Explain MVC.", "MVC separates: Model (data), View (UI), Controller (logic)."),
    ("What is a binary tree?", "A binary tree is a data structure where each node has at most two children."),
    ("Explain polymorphism.", "Polymorphism allows objects of different types to be treated through a common interface."),
    ("What is a race condition?", "A race condition occurs when behavior depends on the timing of uncontrolled events."),
    ("What is memoization?", "Memoization caches function results to avoid redundant computation."),
    ("What is a semaphore?", "A semaphore controls access to a shared resource by multiple threads."),
    ("Explain dependency injection.", "DI: objects receive dependencies from outside rather than creating them."),
    ("What is the strategy pattern?", "Strategy pattern defines a family of interchangeable algorithms."),
]

rag_topics = [
    {"query": "How to optimize PostgreSQL queries?", "docs": ["Use EXPLAIN ANALYZE.", "Index filtered columns.", "Avoid SELECT *."], "answer": "Use EXPLAIN ANALYZE, index columns, and fetch only needed fields."},
    {"query": "How to secure a Node.js API?", "docs": ["Validate inputs.", "Use helmet.js.", "Rate limit requests."], "answer": "Validate inputs, use helmet.js, rate limit, and use HTTPS."},
    {"query": "How to implement caching?", "docs": ["Use Redis for server cache.", "Set HTTP cache headers.", "Invalidation strategies."], "answer": "Redis for server cache, proper headers, and invalidation strategy."},
    {"query": "How to handle DB migrations?", "docs": ["Use Alembic or Flyway.", "Reversible migrations.", "Test in staging."], "answer": "Use migration tools, make them reversible, test in staging first."},
    {"query": "How to monitor production apps?", "docs": ["Structured logging.", "Metrics dashboards.", "Alert on SLIs."], "answer": "Structured logging, metrics dashboards, alerts on SLIs, distributed tracing."},
    {"query": "How to design a REST API?", "docs": ["Resource-based URLs.", "Version from day one.", "Consistent errors."], "answer": "Resource URLs, HTTP verbs, versioning, consistent error formats."},
    {"query": "How to implement auth in a SPA?", "docs": ["OAuth 2.0 with PKCE.", "Tokens in memory.", "Silent refresh."], "answer": "OAuth 2.0 PKCE, tokens in memory, silent refresh, server-side validation."},
    {"query": "How to set up Python CI/CD?", "docs": ["GitHub Actions YAML.", "Parallel lint/test.", "Auto-deploy on main."], "answer": "GitHub Actions, parallel lint/test, auto-deploy on main branch."},
    {"query": "How to containerize Django?", "docs": ["Multi-stage Docker builds.", "Non-root user.", "docker-compose for dev."], "answer": "Multi-stage builds, non-root, docker-compose, health checks."},
    {"query": "How to handle traffic spikes?", "docs": ["Auto-scaling.", "CDN for static.", "Circuit breakers."], "answer": "Auto-scale, CDN, circuit breakers, caching, async processing."},
    {"query": "How to implement search?", "docs": ["Use Elasticsearch or Meilisearch.", "Tokenize and stem.", "Relevance scoring."], "answer": "Use a search engine like Elasticsearch, with tokenization and relevance scoring."},
    {"query": "How to manage secrets?", "docs": ["Use a vault like HashiCorp Vault.", "Never commit secrets.", "Rotate regularly."], "answer": "Use a vault, never commit secrets, rotate keys, use env vars in production."},
    {"query": "How to implement pagination?", "docs": ["Cursor-based for large sets.", "Offset for small sets.", "Return total count."], "answer": "Cursor-based for scale, offset for simplicity, always return metadata."},
    {"query": "How to handle file uploads?", "docs": ["Stream large files.", "Validate file types.", "Use S3 for storage."], "answer": "Stream uploads, validate types/sizes, store in S3, generate signed URLs."},
    {"query": "How to implement WebSockets?", "docs": ["Use Socket.io or native WS.", "Handle reconnection.", "Scale with Redis adapter."], "answer": "Use Socket.io, handle reconnects, scale horizontally with Redis pub/sub."},
]

agent_tasks = [
    "Find the latest Python release and summarize changes",
    "Research best database for time-series data",
    "Compare AWS Lambda vs Cloud Functions pricing",
    "Create a deployment checklist for a microservice",
    "Analyze error logs and suggest fixes",
    "Review this PR for security vulnerabilities",
    "Generate unit tests for the auth module",
    "Optimize slow dashboard queries",
    "Write API docs for the user endpoint",
    "Debug the memory leak in the worker",
    "Set up monitoring for the new service",
    "Migrate the database schema to v3",
    "Implement rate limiting for the API",
    "Refactor the payment processing module",
    "Create a load testing plan",
]

models = ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo", "claude-3.5-sonnet", "claude-3-haiku", "gemini-1.5-pro", "llama-3.1-70b"]
trace_names = ["simple-qa", "customer-support", "code-assistant", "docs-search", "chat-completion", "summarizer", "translator"]
tool_names = ["web-search", "code-search", "db-query", "file-read", "calculator", "api-call", "shell-exec", "browser"]

# --- 250 simple Q&A traces ---
print("Generating 250 Q&A traces...")
for i in range(250):
    q, a = random.choice(qa_pairs)
    model = random.choice(models)

    with langfuse.start_as_current_observation(
        name=random.choice(trace_names),
        as_type="span",
        input={"question": q},
        metadata={"source": "demo-500", "model": model, "user_id": f"user-{random.randint(1, 50)}"},
    ) as span:
        with langfuse.start_as_current_observation(
            name="llm-call",
            as_type="generation",
            model=model,
            input=[{"role": "user", "content": q}],
            output=a,
            usage_details={"input": random.randint(15, 120), "output": random.randint(20, 200)},
            metadata={"temperature": round(random.uniform(0.0, 1.0), 1)},
        ):
            pass
        span.update(output={"answer": a})

    if random.random() < 0.6:
        langfuse.create_score(name="quality", value=round(random.uniform(0.2, 1.0), 2), trace_id=span.trace_id)
    if random.random() < 0.5:
        langfuse.create_score(name="relevance", value=round(random.uniform(0.3, 1.0), 2), trace_id=span.trace_id)
    if random.random() < 0.25:
        langfuse.create_score(name="user-feedback", value=random.choice([0, 1]), trace_id=span.trace_id, data_type="NUMERIC")

    if (i + 1) % 50 == 0:
        print(f"  ...{i + 1}/250")
        langfuse.flush()

# --- 150 RAG pipeline traces ---
print("Generating 150 RAG traces...")
for i in range(150):
    item = random.choice(rag_topics)
    model = random.choice(["gpt-4o", "claude-3.5-sonnet", "gemini-1.5-pro"])

    with langfuse.start_as_current_observation(
        name="rag-pipeline",
        as_type="span",
        input={"query": item["query"]},
        metadata={"pipeline": random.choice(["rag-v1", "rag-v2", "rag-v3"]), "user_id": f"user-{random.randint(1, 50)}"},
    ) as rag_span:
        with langfuse.start_as_current_observation(
            name="embed-query", as_type="embedding", model="text-embedding-3-small",
            input=item["query"], usage_details={"input": random.randint(8, 30)},
        ):
            pass
        with langfuse.start_as_current_observation(
            name="vector-search", as_type="retriever",
            input={"top_k": random.choice([3, 5, 10])},
            output={"documents": item["docs"], "count": len(item["docs"])},
        ):
            pass
        ctx = "\n".join(item["docs"])
        with langfuse.start_as_current_observation(
            name="generate-answer", as_type="generation", model=model,
            input=[{"role": "system", "content": f"Context:\n{ctx}"}, {"role": "user", "content": item["query"]}],
            output=item["answer"],
            usage_details={"input": random.randint(150, 500), "output": random.randint(50, 200)},
        ):
            pass
        rag_span.update(output={"answer": item["answer"]})

    langfuse.create_score(name="faithfulness", value=round(random.uniform(0.4, 1.0), 2), trace_id=rag_span.trace_id)
    langfuse.create_score(name="relevance", value=round(random.uniform(0.3, 1.0), 2), trace_id=rag_span.trace_id)
    if random.random() < 0.3:
        langfuse.create_score(name="groundedness", value=round(random.uniform(0.5, 1.0), 2), trace_id=rag_span.trace_id)

    if (i + 1) % 50 == 0:
        print(f"  ...{i + 1}/150")
        langfuse.flush()

# --- 100 agent traces ---
print("Generating 100 agent traces...")
for i in range(100):
    task = random.choice(agent_tasks)
    num_steps = random.randint(2, 6)

    with langfuse.start_as_current_observation(
        name="agent-workflow", as_type="agent",
        input={"task": task},
        metadata={"agent_version": random.choice(["v1.0", "v1.1", "v2.0"]), "user_id": f"user-{random.randint(1, 50)}"},
    ) as agent_span:
        for step in range(num_steps):
            tool = random.choice(tool_names)
            with langfuse.start_as_current_observation(
                name=f"tool-{tool}", as_type="tool",
                input={"action": tool, "args": {"query": f"step {step+1}: {task[:30]}"}},
                output={"result": f"{tool} returned data for step {step+1}"},
            ):
                pass
        with langfuse.start_as_current_observation(
            name="final-synthesis", as_type="generation",
            model=random.choice(models),
            input=[{"role": "user", "content": task}],
            output=f"Completed: {task}. Findings from {num_steps} research steps.",
            usage_details={"input": random.randint(200, 800), "output": random.randint(100, 400)},
        ):
            pass
        agent_span.update(output={"result": f"Done in {num_steps} steps"})

    langfuse.create_score(name="task-completion", value=round(random.uniform(0.4, 1.0), 2), trace_id=agent_span.trace_id)
    if random.random() < 0.4:
        langfuse.create_score(name="user-feedback", value=random.choice([0, 1]), trace_id=agent_span.trace_id, data_type="NUMERIC")

    if (i + 1) % 25 == 0:
        print(f"  ...{i + 1}/100")
        langfuse.flush()

print("\nFinal flush...")
langfuse.flush()
print("\nDone! 500 new traces:")
print("  - 250 Q&A traces")
print("  - 150 RAG pipelines")
print("  - 100 agent workflows")
print("  - 50 simulated users, 7 models, multiple score types")
