"""
Langfuse Demo - Large Scale (100+ traces)
Generates realistic, varied data for an authentic Langfuse dashboard.
"""
from dotenv import load_dotenv
load_dotenv()

import random
import time
from langfuse import Langfuse

langfuse = Langfuse()
langfuse.auth_check()
print("Auth OK. Generating ~100 traces...\n")

# --- Realistic Q&A pairs across domains ---
qa_pairs = [
    ("What is Python?", "Python is a high-level, interpreted programming language."),
    ("Explain Docker containers.", "Docker containers package applications with dependencies into isolated units."),
    ("What is a REST API?", "A REST API uses HTTP methods to interact with resources via URLs."),
    ("What is machine learning?", "ML is a subset of AI where systems learn patterns from data."),
    ("Explain microservices.", "Microservices split an app into small, independently deployable services."),
    ("What is Kubernetes?", "Kubernetes orchestrates containerized workloads across clusters."),
    ("What is SQL injection?", "SQL injection is an attack that inserts malicious SQL into queries."),
    ("What is a neural network?", "A neural network is layers of interconnected nodes that learn patterns."),
    ("Explain TCP vs UDP.", "TCP is reliable and ordered; UDP is faster but unreliable."),
    ("What is Git?", "Git is a distributed version control system for tracking code changes."),
    ("What is a hash table?", "A hash table maps keys to values using a hash function for O(1) lookups."),
    ("Explain OAuth 2.0.", "OAuth 2.0 is an authorization framework using tokens for delegated access."),
    ("What is CORS?", "CORS allows servers to specify who can access resources cross-origin."),
    ("What is a load balancer?", "A load balancer distributes traffic across multiple servers."),
    ("Explain CAP theorem.", "CAP states distributed systems can guarantee only 2 of: consistency, availability, partition tolerance."),
    ("What is WebSocket?", "WebSocket provides full-duplex communication over a single TCP connection."),
    ("Explain ACID properties.", "ACID ensures database transactions are Atomic, Consistent, Isolated, and Durable."),
    ("What is CI/CD?", "CI/CD automates building, testing, and deploying code changes."),
    ("What is a CDN?", "A CDN caches content at edge locations to reduce latency globally."),
    ("Explain GraphQL vs REST.", "GraphQL lets clients request exactly the data they need; REST uses fixed endpoints."),
    ("What is Redis?", "Redis is an in-memory key-value store used for caching and messaging."),
    ("What is a JWT?", "A JWT is a signed token containing claims for stateless authentication."),
    ("Explain event-driven architecture.", "EDA uses events to trigger and communicate between decoupled services."),
    ("What is a reverse proxy?", "A reverse proxy sits in front of servers, forwarding client requests."),
    ("What is DNS?", "DNS translates domain names to IP addresses."),
    ("Explain the OSI model.", "The OSI model has 7 layers from physical to application for network communication."),
    ("What is NoSQL?", "NoSQL databases store data in non-tabular formats like documents, graphs, or key-value pairs."),
    ("What is TLS/SSL?", "TLS encrypts data in transit between client and server."),
    ("Explain eventual consistency.", "Eventual consistency means all replicas converge to the same state over time."),
    ("What is a message queue?", "A message queue decouples producers and consumers with async message passing."),
    ("What is serverless computing?", "Serverless lets you run code without managing servers; you pay per execution."),
    ("Explain blue-green deployment.", "Blue-green runs two identical environments and switches traffic for zero-downtime deploys."),
    ("What is rate limiting?", "Rate limiting restricts how many requests a client can make in a time window."),
    ("What is a monorepo?", "A monorepo stores multiple projects in a single repository."),
    ("Explain database sharding.", "Sharding splits a database across multiple machines by partitioning data."),
    ("What is gRPC?", "gRPC is a high-performance RPC framework using Protocol Buffers and HTTP/2."),
    ("What is a design pattern?", "A design pattern is a reusable solution to a common software design problem."),
    ("Explain the singleton pattern.", "Singleton ensures a class has only one instance with a global access point."),
    ("What is observability?", "Observability is understanding system state through logs, metrics, and traces."),
    ("What is a feature flag?", "Feature flags toggle functionality on/off without deploying new code."),
    ("Explain A/B testing.", "A/B testing compares two variants to determine which performs better."),
    ("What is technical debt?", "Technical debt is the cost of shortcuts that make future changes harder."),
    ("What is an ORM?", "An ORM maps database tables to objects in code, abstracting raw SQL."),
    ("Explain idempotency.", "An idempotent operation produces the same result regardless of how many times it runs."),
    ("What is a deadlock?", "A deadlock is when two processes each wait for the other to release a resource."),
    ("What is containerization?", "Containerization packages code and dependencies into portable, isolated units."),
    ("Explain the pub/sub pattern.", "Pub/sub decouples publishers from subscribers using a message broker."),
    ("What is infrastructure as code?", "IaC manages infrastructure through code files instead of manual configuration."),
    ("What is a data pipeline?", "A data pipeline automates extracting, transforming, and loading data between systems."),
    ("Explain the MVC pattern.", "MVC separates an app into Model (data), View (UI), and Controller (logic)."),
]

rag_topics = [
    {
        "query": "How to optimize PostgreSQL queries?",
        "docs": ["Use EXPLAIN ANALYZE to identify slow queries.", "Create indexes on frequently filtered columns.", "Avoid SELECT * and fetch only needed columns."],
        "answer": "Use EXPLAIN ANALYZE, add indexes on filtered columns, fetch only needed columns, and consider connection pooling.",
    },
    {
        "query": "How to secure a Node.js API?",
        "docs": ["Validate all input with a schema validator like Joi.", "Use helmet.js for HTTP security headers.", "Implement rate limiting with express-rate-limit."],
        "answer": "Validate inputs, use helmet.js, implement rate limiting, use HTTPS, and sanitize data to prevent injection.",
    },
    {
        "query": "How to implement caching in a web app?",
        "docs": ["Use Redis for server-side caching of expensive queries.", "Set HTTP cache headers for static assets.", "Implement cache invalidation strategies."],
        "answer": "Use Redis for server-side caching, set proper cache headers, implement invalidation, and consider CDN for static assets.",
    },
    {
        "query": "How to handle database migrations?",
        "docs": ["Use a migration tool like Alembic or Flyway.", "Always create reversible migrations.", "Test migrations on a staging database first."],
        "answer": "Use migration tools (Alembic/Flyway), make migrations reversible, test in staging, and back up before running in production.",
    },
    {
        "query": "How to monitor a production application?",
        "docs": ["Set up structured logging with correlation IDs.", "Use metrics dashboards for latency, errors, and throughput.", "Configure alerting on key SLIs."],
        "answer": "Implement structured logging, set up metrics dashboards, configure alerts on SLIs, and use distributed tracing.",
    },
    {
        "query": "How to design a REST API?",
        "docs": ["Use nouns for resources and HTTP verbs for actions.", "Version your API from day one.", "Return consistent error response formats."],
        "answer": "Use resource-based URLs with HTTP verbs, version from the start, return consistent errors, and paginate list endpoints.",
    },
    {
        "query": "How to implement authentication in a SPA?",
        "docs": ["Use OAuth 2.0 with PKCE for public clients.", "Store tokens in memory, not localStorage.", "Implement silent refresh for token renewal."],
        "answer": "Use OAuth 2.0 with PKCE, store tokens in memory, implement silent refresh, and validate tokens server-side.",
    },
    {
        "query": "How to set up CI/CD for a Python project?",
        "docs": ["Use GitHub Actions or GitLab CI with a YAML config.", "Run linting, type checking, and tests in parallel.", "Deploy automatically on main branch merges."],
        "answer": "Configure GitHub Actions, run lint/type-check/tests in parallel, pin dependencies, and auto-deploy on main merges.",
    },
    {
        "query": "How to containerize a Django app?",
        "docs": ["Use multi-stage Docker builds to reduce image size.", "Run as non-root user for security.", "Use docker-compose for local dev with Postgres and Redis."],
        "answer": "Use multi-stage builds, run as non-root, use docker-compose for dev, and configure health checks.",
    },
    {
        "query": "How to handle high traffic spikes?",
        "docs": ["Implement auto-scaling based on CPU/memory metrics.", "Use a CDN for static content offloading.", "Add circuit breakers to prevent cascade failures."],
        "answer": "Auto-scale on metrics, use CDN, implement circuit breakers, add caching layers, and use async processing for non-critical work.",
    },
]

models = ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo", "claude-3-sonnet", "claude-3-haiku"]
trace_names = ["simple-qa", "customer-support", "code-assistant", "docs-search", "chat-completion"]

# --- Generate ~50 simple Q&A traces ---
print("Generating 50 simple Q&A traces...")
for i in range(50):
    q, a = random.choice(qa_pairs)
    model = random.choice(models)
    trace_name = random.choice(trace_names)

    # Add slight variation
    quality = round(random.uniform(0.3, 1.0), 2)
    latency_ms = random.randint(200, 3000)

    with langfuse.start_as_current_observation(
        name=trace_name,
        as_type="span",
        input={"question": q},
        metadata={"source": "demo-bulk", "model": model, "latency_ms": latency_ms, "user_id": f"user-{random.randint(1, 20)}"},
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

    # Score ~70% of traces
    if random.random() < 0.7:
        langfuse.create_score(name="quality", value=quality, trace_id=span.trace_id)
        langfuse.create_score(name="relevance", value=round(random.uniform(0.2, 1.0), 2), trace_id=span.trace_id)
    if random.random() < 0.3:
        langfuse.create_score(name="user-feedback", value=random.choice([0, 1]), trace_id=span.trace_id, data_type="NUMERIC")

    if (i + 1) % 10 == 0:
        print(f"  ...{i + 1}/50")

# --- Generate 30 RAG pipeline traces ---
print("Generating 30 RAG pipeline traces...")
for i in range(30):
    item = random.choice(rag_topics)
    model = random.choice(["gpt-4o", "claude-3-sonnet"])

    with langfuse.start_as_current_observation(
        name="rag-pipeline",
        as_type="span",
        input={"query": item["query"]},
        metadata={"pipeline": random.choice(["rag-v1", "rag-v2"]), "user_id": f"user-{random.randint(1, 20)}"},
    ) as rag_span:
        with langfuse.start_as_current_observation(
            name="embed-query",
            as_type="embedding",
            model="text-embedding-3-small",
            input=item["query"],
            usage_details={"input": random.randint(8, 30)},
        ):
            pass

        with langfuse.start_as_current_observation(
            name="vector-search",
            as_type="retriever",
            input={"top_k": random.choice([3, 5, 10])},
            output={"documents": item["docs"], "count": len(item["docs"])},
            metadata={"index": "main-kb", "similarity": round(random.uniform(0.7, 0.99), 2)},
        ):
            pass

        ctx = "\n".join(item["docs"])
        with langfuse.start_as_current_observation(
            name="generate-answer",
            as_type="generation",
            model=model,
            input=[
                {"role": "system", "content": f"Context:\n{ctx}"},
                {"role": "user", "content": item["query"]},
            ],
            output=item["answer"],
            usage_details={"input": random.randint(150, 500), "output": random.randint(50, 200)},
            metadata={"temperature": 0.3},
        ):
            pass

        rag_span.update(output={"answer": item["answer"]})

    langfuse.create_score(name="faithfulness", value=round(random.uniform(0.5, 1.0), 2), trace_id=rag_span.trace_id)
    langfuse.create_score(name="relevance", value=round(random.uniform(0.4, 1.0), 2), trace_id=rag_span.trace_id)

    if (i + 1) % 10 == 0:
        print(f"  ...{i + 1}/30")

# --- Generate 20 multi-step agent traces ---
print("Generating 20 agent traces...")
agent_tasks = [
    "Find the latest Python release and summarize changes",
    "Research best database for time-series data",
    "Compare AWS Lambda vs Google Cloud Functions pricing",
    "Create a deployment checklist for a new microservice",
    "Analyze error logs and suggest fixes",
    "Review this PR for security vulnerabilities",
    "Generate unit tests for the auth module",
    "Optimize slow database queries in the dashboard",
    "Write API documentation for the user endpoint",
    "Debug the memory leak in the worker service",
]

tool_names = ["web-search", "code-search", "db-query", "file-read", "calculator", "api-call"]

for i in range(20):
    task = random.choice(agent_tasks)
    num_steps = random.randint(2, 5)

    with langfuse.start_as_current_observation(
        name="agent-workflow",
        as_type="agent",
        input={"task": task},
        metadata={"agent_version": random.choice(["v1.0", "v1.1", "v2.0"]), "user_id": f"user-{random.randint(1, 20)}"},
    ) as agent_span:
        for step in range(num_steps):
            tool = random.choice(tool_names)
            with langfuse.start_as_current_observation(
                name=f"tool-{tool}",
                as_type="tool",
                input={"action": tool, "args": {"query": f"step {step+1} for: {task[:30]}"}},
                output={"result": f"Tool {tool} returned data for step {step+1}"},
                metadata={"step": step + 1},
            ):
                pass

        # Final generation
        with langfuse.start_as_current_observation(
            name="final-synthesis",
            as_type="generation",
            model=random.choice(models),
            input=[{"role": "user", "content": task}],
            output=f"Completed analysis: {task}. Here are the findings based on {num_steps} research steps.",
            usage_details={"input": random.randint(200, 800), "output": random.randint(100, 400)},
        ):
            pass

        agent_span.update(output={"result": f"Task completed with {num_steps} steps"})

    langfuse.create_score(name="task-completion", value=round(random.uniform(0.5, 1.0), 2), trace_id=agent_span.trace_id)

    if (i + 1) % 10 == 0:
        print(f"  ...{i + 1}/20")

# --- Add more dataset items ---
print("Expanding dataset...")
extra_items = [
    {"input": {"question": "What is the Pythagorean theorem?"}, "expected_output": "a^2 + b^2 = c^2"},
    {"input": {"question": "What is HTTP status 404?"}, "expected_output": "Not Found - the requested resource does not exist"},
    {"input": {"question": "What does SOLID stand for?"}, "expected_output": "Single responsibility, Open-closed, Liskov substitution, Interface segregation, Dependency inversion"},
    {"input": {"question": "What is Big O notation?"}, "expected_output": "A mathematical notation describing the upper bound of an algorithm's time or space complexity"},
    {"input": {"question": "What is a primary key?"}, "expected_output": "A unique identifier for each record in a database table"},
    {"input": {"question": "What is recursion?"}, "expected_output": "A function that calls itself to solve smaller instances of the same problem"},
    {"input": {"question": "What is the difference between stack and heap?"}, "expected_output": "Stack is for static allocation and function calls; heap is for dynamic allocation"},
    {"input": {"question": "What is a foreign key?"}, "expected_output": "A field that references the primary key of another table to establish a relationship"},
    {"input": {"question": "What is dependency injection?"}, "expected_output": "A pattern where objects receive their dependencies from external sources rather than creating them"},
    {"input": {"question": "What is the time complexity of binary search?"}, "expected_output": "O(log n)"},
]

for di in extra_items:
    langfuse.create_dataset_item(
        dataset_name="qa-golden-set",
        input=di["input"],
        expected_output=di["expected_output"],
    )

print("Flushing all data...")
langfuse.flush()
print("\nDone! ~100 traces generated:")
print("  - 50 simple Q&A traces (varied models, scores)")
print("  - 30 RAG pipeline traces (embed -> retrieve -> generate)")
print("  - 20 agent workflow traces (multi-tool steps)")
print("  - 15 dataset items total")
print("\nOpen http://localhost:3000 to explore!")
