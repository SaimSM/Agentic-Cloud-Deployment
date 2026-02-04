# Research Findings: Phase V Contracts

**Feature Branch**: `001-phase-v-contracts`  
**Created**: 2026-02-04
**Source**: Research tasks (T001-T007) from `tasks.md`

## Resolved NEEDS CLARIFICATION Items from plan.md

### 1. Best practices for Python FastAPI in event-driven, Dapr-integrated microservices

**Decision**:
*   **Project Structure**: Modular, separating API, business logic (services), data access (repositories), event handling. Utilize FastAPI's dependency injection for clean architecture.
*   **Stateless APIs**: Use JWT for authentication; externalize all state to DB or event streams.
*   **Event-Driven**: Integrate with `aio_pika` or an async Kafka client for direct Kafka interaction, or more likely, rely on Dapr's abstraction. Use FastAPI `startup`/`shutdown` events for lifecycle. Pydantic models for event validation.
*   **Dapr Integration**: Leverage Dapr Python SDK. Sidecar handles pub/sub. Application code interacts with Dapr API (`DaprClient`).
*   **Error Handling**: Implement custom exception handlers for consistent API error responses.
*   **Performance**: Async FastAPI, optimized DB queries, caching (e.g., Dapr state management).

### 2. OpenAI ChatKit UI integration specifics with custom stateless FastAPI backend

**Decision**:
*   **Configuration**: Configure ChatKit UI to send messages to custom FastAPI endpoint (`POST /api/{user_id}/chat`). Override default API call handlers.
*   **Message Format**: Ensure backend adheres to ChatKit UI's expected message format.
*   **State Management**: UI sends each message; backend reconstructs conversation history from DB.
*   **Updates**: Use standard HTTP request/response for simplicity, potentially exploring SSE/WebSockets if ChatKit UI supports streaming.
*   **Authentication**: UI passes JWT token with requests; backend validates.

### 3. Production-grade SQLModel/Neon PostgreSQL configurations and deployment in Kubernetes

**Decision**:
*   **Connection Pooling**: Utilize `pgbouncer` sidecar or `SQLAlchemy`'s connection pooling with appropriate settings.
*   **Secrets Management**: Kubernetes Secrets for Neon connection strings, injected as environment variables.
*   **Schema Migrations**: Use Alembic (for `SQLModel`) integrated into CI/CD, possibly as a Kubernetes init container or job.
*   **Asynchronous Operations**: `SQLModel` with `asyncpg` driver for async DB interactions.
*   **Session Management**: FastAPI dependency injection for DB session lifecycle.

### 4. Kafka topic design and versioning for cloud-native eventing

**Decision**:
*   **Naming**: Consistent convention (e.g., `<domain>.<entity>.<action>.v<version>`).
*   **Partitioning**: Based on throughput and consumer parallelism; key messages by ID for order.
*   **Replication Factor**: 3 for production.
*   **Retention**: Define appropriate message retention policies.
*   **Event Schemas**: Use Schema Registry (e.g., Confluent) for Avro/JSON Schema.
*   **Schema Evolution**: Implement backward/forward compatibility.
*   **Versioning**: Embed version in payload or topic name (`task.created.v1`); new topic for breaking changes.
*   **Headers**: Use for metadata (correlation IDs, event type, timestamp).

### 5. Dapr Kafka Pub/Sub component configuration for production use

**Decision**:
*   **YAML Definition**: `pubsub.kafka` type, `metadata` including `brokers`, `consumerGroup`.
*   **Authentication**: Use `saslUsername`, `saslPassword`, `saslMechanism`, `tlsRequired` as needed, sourced from Kubernetes Secrets.
*   **CloudEvents**: Leverage Dapr's default CloudEvents envelope for standardization.
*   **Resiliency**: Apply Dapr's built-in resiliency policies.
*   **Message Delivery**: Implement idempotency in application code for "at-least-once" guarantee.

### 6. Seamless integration and workflow for AI-assisted DevOps tools (kubectl-ai, kagent, Docker AI Agent - Gordon)

**Decision**:
*   **Orchestration**: A higher-level DevOps Orchestration Agent to sequence calls.
*   **`kubectl-ai`**: Invoke for manifest generation/validation, cluster state analysis.
*   **`kagent`**: Use for cluster optimization suggestions and misconfiguration detection.
*   **Gordon (Docker AI Agent)**: Optimize `Dockerfile`s, generate from application code.
*   **Reusability**: Outputs (optimized `Dockerfile`s, manifests) and integration patterns are reusable artifacts.

### 7. Comprehensive testing strategy and frameworks for multi-service event-driven system

**Decision**:
*   **Unit Tests**: `pytest` (Python backend), `Jest`/`Vitest` (Frontend). Mock DB/services.
*   **Integration Tests**: `httpx.AsyncClient` (API), `testcontainers` (Kafka/Dapr/DB), `Pact`/`Spring Cloud Contract` (contract testing for events).
*   **E2E Tests**: `Playwright`/`Cypress` for UI interaction. Deployments to Minikube/staging cloud environments.
*   **Scalability/Resilience**: `k6`/`Locust` for load, `LitmusChaos`/`Chaos Mesh` for chaos engineering.
*   **Agent-Driven Testing**: Agents generate tests, set up environments, execute, and analyze results based on spec/acceptance criteria.
