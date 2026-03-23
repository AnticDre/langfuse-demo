"""
Langfuse Demo - 5000 traces bulk generation.
Runs in batches with periodic flushes to avoid memory issues.
"""
from dotenv import load_dotenv
load_dotenv()

import random
from langfuse import Langfuse

langfuse = Langfuse()
langfuse.auth_check()
print("Auth OK. Generating 5000 traces...\n")

qa_pairs = [
    ("What is Python?", "Python is a high-level, interpreted programming language."),
    ("Explain Docker containers.", "Docker containers package apps with dependencies into isolated units."),
    ("What is a REST API?", "A REST API uses HTTP methods to interact with resources via URLs."),
    ("What is machine learning?", "ML is a subset of AI where systems learn patterns from data."),
    ("Explain microservices.", "Microservices split an app into small, independently deployable services."),
    ("What is Kubernetes?", "Kubernetes orchestrates containerized workloads across clusters."),
    ("What is SQL injection?", "SQL injection inserts malicious SQL into application queries."),
    ("What is a neural network?", "A neural network is layers of interconnected nodes that learn patterns."),
    ("Explain TCP vs UDP.", "TCP is reliable and ordered; UDP is faster but unreliable."),
    ("What is Git?", "Git is a distributed version control system."),
    ("What is a hash table?", "A hash table maps keys to values via a hash function for O(1) lookups."),
    ("Explain OAuth 2.0.", "OAuth 2.0 is an authorization framework using tokens."),
    ("What is CORS?", "CORS lets servers specify who can access resources cross-origin."),
    ("What is a load balancer?", "A load balancer distributes traffic across servers."),
    ("Explain CAP theorem.", "CAP: only 2 of consistency, availability, partition tolerance."),
    ("What is WebSocket?", "WebSocket provides full-duplex communication over TCP."),
    ("Explain ACID.", "ACID: Atomic, Consistent, Isolated, Durable transactions."),
    ("What is CI/CD?", "CI/CD automates building, testing, and deploying code."),
    ("What is a CDN?", "A CDN caches content at edge locations for low latency."),
    ("GraphQL vs REST?", "GraphQL: flexible queries. REST: fixed endpoints."),
    ("What is Redis?", "Redis is an in-memory key-value store."),
    ("What is a JWT?", "A JWT is a signed token for stateless auth."),
    ("Event-driven architecture?", "EDA uses events to communicate between decoupled services."),
    ("What is a reverse proxy?", "A reverse proxy forwards client requests to backend servers."),
    ("What is DNS?", "DNS translates domain names to IP addresses."),
    ("What is NoSQL?", "NoSQL stores data in non-tabular formats."),
    ("What is TLS?", "TLS encrypts data in transit."),
    ("Eventual consistency?", "All replicas converge to the same state over time."),
    ("What is a message queue?", "Decouples producers and consumers with async messaging."),
    ("What is serverless?", "Run code without managing servers; pay per execution."),
    ("What is rate limiting?", "Restricts requests per client in a time window."),
    ("Database sharding?", "Splits a database across machines."),
    ("What is gRPC?", "High-performance RPC using Protocol Buffers and HTTP/2."),
    ("What is observability?", "Understanding systems through logs, metrics, and traces."),
    ("What is a feature flag?", "Toggles functionality without deploying code."),
    ("What is an ORM?", "Maps database tables to objects, abstracting SQL."),
    ("What is idempotency?", "Same result no matter how many times you call it."),
    ("What is a deadlock?", "Two processes each waiting for the other's resource."),
    ("Pub/sub pattern?", "Decouples publishers from subscribers via a broker."),
    ("What is IaC?", "Manages infrastructure through code."),
    ("What is a data pipeline?", "Automates ETL between systems."),
    ("Explain MVC.", "Model (data), View (UI), Controller (logic)."),
    ("What is a binary tree?", "Each node has at most two children."),
    ("What is polymorphism?", "Objects of different types share a common interface."),
    ("What is a race condition?", "Behavior depends on timing of uncontrolled events."),
    ("What is memoization?", "Caches function results to skip redundant computation."),
    ("What is a semaphore?", "Controls concurrent access to a shared resource."),
    ("Dependency injection?", "Objects receive dependencies externally."),
    ("Strategy pattern?", "Family of interchangeable algorithms."),
    ("What is recursion?", "A function that calls itself on smaller subproblems."),
    ("What is a singleton?", "Ensures only one instance of a class exists."),
    ("What is CQRS?", "Separates read and write models for scalability."),
    ("What is a saga pattern?", "Manages distributed transactions across services."),
    ("What is blue-green deploy?", "Two identical envs; switch traffic for zero downtime."),
    ("What is canary deploy?", "Roll out changes to a small subset of users first."),
    ("What is a monorepo?", "Multiple projects in a single repository."),
    ("What is technical debt?", "Cost of shortcuts that make future changes harder."),
    ("What is A/B testing?", "Compares two variants to find which performs better."),
    ("What is the factory pattern?", "Creates objects without specifying exact classes."),
    ("What is Big O?", "Describes upper bound of algorithm complexity."),
]

rag_topics = [
    {"q": "How to optimize PostgreSQL?", "docs": ["EXPLAIN ANALYZE.", "Index columns.", "Avoid SELECT *."], "a": "Use EXPLAIN ANALYZE, index columns, fetch only needed fields."},
    {"q": "How to secure Node.js?", "docs": ["Validate inputs.", "Use helmet.js.", "Rate limit."], "a": "Validate inputs, helmet.js, rate limit, HTTPS."},
    {"q": "How to implement caching?", "docs": ["Redis server cache.", "HTTP cache headers.", "Invalidation."], "a": "Redis, proper headers, invalidation strategy."},
    {"q": "How to handle DB migrations?", "docs": ["Alembic/Flyway.", "Reversible.", "Test staging."], "a": "Migration tools, reversible, test in staging."},
    {"q": "How to monitor production?", "docs": ["Structured logging.", "Dashboards.", "Alerts on SLIs."], "a": "Logging, dashboards, SLI alerts, tracing."},
    {"q": "How to design REST APIs?", "docs": ["Resource URLs.", "Version.", "Consistent errors."], "a": "Resource URLs, versioning, consistent errors."},
    {"q": "SPA authentication?", "docs": ["OAuth PKCE.", "Tokens in memory.", "Silent refresh."], "a": "OAuth PKCE, memory tokens, silent refresh."},
    {"q": "Python CI/CD setup?", "docs": ["GitHub Actions.", "Parallel tests.", "Auto-deploy."], "a": "GitHub Actions, parallel tests, auto-deploy on main."},
    {"q": "Containerize Django?", "docs": ["Multi-stage builds.", "Non-root.", "docker-compose."], "a": "Multi-stage, non-root, docker-compose, healthchecks."},
    {"q": "Handle traffic spikes?", "docs": ["Auto-scale.", "CDN.", "Circuit breakers."], "a": "Auto-scale, CDN, circuit breakers, async processing."},
    {"q": "Implement search?", "docs": ["Elasticsearch.", "Tokenize/stem.", "Relevance scoring."], "a": "Elasticsearch with tokenization and relevance scoring."},
    {"q": "Manage secrets?", "docs": ["HashiCorp Vault.", "Never commit.", "Rotate keys."], "a": "Vault, never commit secrets, rotate regularly."},
    {"q": "Implement pagination?", "docs": ["Cursor-based.", "Offset.", "Total count."], "a": "Cursor for scale, offset for simplicity."},
    {"q": "Handle file uploads?", "docs": ["Stream large files.", "Validate types.", "S3 storage."], "a": "Stream, validate, S3, signed URLs."},
    {"q": "WebSocket implementation?", "docs": ["Socket.io.", "Reconnection.", "Redis adapter."], "a": "Socket.io, reconnects, Redis pub/sub for scale."},
    {"q": "How to do logging?", "docs": ["Use structured JSON logs.", "Add correlation IDs.", "Centralize with ELK."], "a": "Structured JSON, correlation IDs, centralized with ELK."},
    {"q": "How to write tests?", "docs": ["Unit tests for logic.", "Integration for APIs.", "Mock external deps."], "a": "Unit for logic, integration for APIs, mock externals."},
    {"q": "How to handle errors?", "docs": ["Catch specific exceptions.", "Log with context.", "Retry transient failures."], "a": "Specific exceptions, contextual logging, retry transient."},
    {"q": "Data validation best practices?", "docs": ["Validate at boundaries.", "Use schemas.", "Fail fast."], "a": "Validate at boundaries, use schemas like Pydantic, fail fast."},
    {"q": "How to do code reviews?", "docs": ["Check logic, not style.", "Small PRs.", "Automate linting."], "a": "Focus on logic, small PRs, automate formatting/linting."},
]

agent_tasks = [
    "Find the latest Python release and summarize", "Research best time-series DB",
    "Compare Lambda vs Cloud Functions", "Create microservice deploy checklist",
    "Analyze error logs", "Review PR for security", "Generate auth unit tests",
    "Optimize slow queries", "Write user API docs", "Debug worker memory leak",
    "Set up monitoring for new service", "Migrate DB schema to v3",
    "Implement API rate limiting", "Refactor payment module",
    "Create load testing plan", "Audit dependency vulnerabilities",
    "Design database schema for chat app", "Benchmark API response times",
    "Investigate 500 errors in production", "Generate test data for QA",
]

models = ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo", "claude-3.5-sonnet", "claude-3-haiku", "gemini-1.5-pro", "gemini-1.5-flash", "llama-3.1-70b", "llama-3.1-8b", "mistral-large"]
trace_names = ["simple-qa", "customer-support", "code-assistant", "docs-search", "chat-completion", "summarizer", "translator", "classifier", "extractor"]
tool_names = ["web-search", "code-search", "db-query", "file-read", "calculator", "api-call", "shell-exec", "browser", "vector-search", "code-interpreter"]

BATCH = 200

# --- 2500 Q&A traces ---
print("Generating 2500 Q&A traces...")
for i in range(2500):
    q, a = random.choice(qa_pairs)
    model = random.choice(models)
    with langfuse.start_as_current_observation(
        name=random.choice(trace_names), as_type="span",
        input={"question": q},
        metadata={"source": "demo-5k", "model": model, "user_id": f"user-{random.randint(1,100)}"},
    ) as span:
        with langfuse.start_as_current_observation(
            name="llm-call", as_type="generation", model=model,
            input=[{"role": "user", "content": q}], output=a,
            usage_details={"input": random.randint(15,120), "output": random.randint(20,200)},
            metadata={"temperature": round(random.uniform(0,1),1)},
        ):
            pass
        span.update(output={"answer": a})
    if random.random() < 0.6:
        langfuse.create_score(name="quality", value=round(random.uniform(0.1,1.0),2), trace_id=span.trace_id)
    if random.random() < 0.5:
        langfuse.create_score(name="relevance", value=round(random.uniform(0.2,1.0),2), trace_id=span.trace_id)
    if random.random() < 0.2:
        langfuse.create_score(name="user-feedback", value=random.choice([0,1]), trace_id=span.trace_id, data_type="NUMERIC")
    if (i+1) % BATCH == 0:
        langfuse.flush()
        print(f"  ...{i+1}/2500")

# --- 1500 RAG traces ---
print("Generating 1500 RAG traces...")
for i in range(1500):
    item = random.choice(rag_topics)
    model = random.choice(["gpt-4o","claude-3.5-sonnet","gemini-1.5-pro","gpt-4o-mini"])
    with langfuse.start_as_current_observation(
        name="rag-pipeline", as_type="span",
        input={"query": item["q"]},
        metadata={"pipeline": random.choice(["rag-v1","rag-v2","rag-v3"]), "user_id": f"user-{random.randint(1,100)}"},
    ) as rag_span:
        with langfuse.start_as_current_observation(
            name="embed-query", as_type="embedding", model="text-embedding-3-small",
            input=item["q"], usage_details={"input": random.randint(8,30)},
        ):
            pass
        with langfuse.start_as_current_observation(
            name="vector-search", as_type="retriever",
            input={"top_k": random.choice([3,5,10])},
            output={"documents": item["docs"], "count": len(item["docs"])},
        ):
            pass
        with langfuse.start_as_current_observation(
            name="generate-answer", as_type="generation", model=model,
            input=[{"role":"system","content":"\n".join(item["docs"])},{"role":"user","content":item["q"]}],
            output=item["a"],
            usage_details={"input": random.randint(150,500), "output": random.randint(50,200)},
        ):
            pass
        rag_span.update(output={"answer": item["a"]})
    langfuse.create_score(name="faithfulness", value=round(random.uniform(0.3,1.0),2), trace_id=rag_span.trace_id)
    langfuse.create_score(name="relevance", value=round(random.uniform(0.2,1.0),2), trace_id=rag_span.trace_id)
    if random.random() < 0.3:
        langfuse.create_score(name="groundedness", value=round(random.uniform(0.4,1.0),2), trace_id=rag_span.trace_id)
    if (i+1) % BATCH == 0:
        langfuse.flush()
        print(f"  ...{i+1}/1500")

# --- 1000 agent traces ---
print("Generating 1000 agent traces...")
for i in range(1000):
    task = random.choice(agent_tasks)
    num_steps = random.randint(2,6)
    with langfuse.start_as_current_observation(
        name="agent-workflow", as_type="agent",
        input={"task": task},
        metadata={"agent_version": random.choice(["v1.0","v1.1","v2.0","v2.1"]), "user_id": f"user-{random.randint(1,100)}"},
    ) as agent_span:
        for s in range(num_steps):
            tool = random.choice(tool_names)
            with langfuse.start_as_current_observation(
                name=f"tool-{tool}", as_type="tool",
                input={"action": tool, "args": {"q": f"step {s+1}: {task[:25]}"}},
                output={"result": f"{tool} data step {s+1}"},
            ):
                pass
        with langfuse.start_as_current_observation(
            name="final-synthesis", as_type="generation",
            model=random.choice(models),
            input=[{"role":"user","content":task}],
            output=f"Completed: {task}. {num_steps} steps.",
            usage_details={"input": random.randint(200,800), "output": random.randint(100,400)},
        ):
            pass
        agent_span.update(output={"result": f"Done in {num_steps} steps"})
    langfuse.create_score(name="task-completion", value=round(random.uniform(0.3,1.0),2), trace_id=agent_span.trace_id)
    if random.random() < 0.35:
        langfuse.create_score(name="user-feedback", value=random.choice([0,1]), trace_id=agent_span.trace_id, data_type="NUMERIC")
    if (i+1) % BATCH == 0:
        langfuse.flush()
        print(f"  ...{i+1}/1000")

print("\nFinal flush...")
langfuse.flush()
print("\nDone! 5000 traces generated:")
print("  - 2500 Q&A")
print("  - 1500 RAG pipelines")
print("  - 1000 agent workflows")
print("  - 100 users, 10 models, multiple scores")
