# Tasks: Phase V Contracts

**Input**: Design documents from `specs/001-phase-v-contracts/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Organization**: Tasks are grouped by logical phase and layer, ensuring dependencies are respected and addressing Phase III, IV, and V reconstruction and evolution.

## Format: `- [ ] [TaskID] [P?] [Story?] Description with file path`

## Phase 0: Outline & Research - Resolving NEEDS CLARIFICATION

**Purpose**: To clarify ambiguous technical choices and establish foundational best practices before concrete design and implementation.
**Goal**: All `NEEDS CLARIFICATION` markers in `plan.md` are resolved.

- [X] T001 Research `Python 3.11 FastAPI` best practices for stateless APIs and event-driven microservices. Consolidate findings in `research.md`.
- [X] T002 Research `OpenAI ChatKit UI` integration patterns for custom backends. Consolidate findings in `research.md`.
- [X] T003 Research `Neon Serverless PostgreSQL` and `SQLModel ORM` production best practices for Kubernetes. Consolidate findings in `research.md`.
- [X] T004 Research `Kafka` topic design and versioning strategies. Consolidate findings in `research.md`.
- [X] T005 Research `Dapr` component configurations for Pub/Sub with Kafka. Consolidate findings in `research.md`.
- [X] T006 Research AI-assisted DevOps tools (kubectl-ai, kagent, Docker AI Agent - Gordon) integration strategies. Consolidate findings in `research.md`.
- [X] T007 Identify suitable testing frameworks and strategies for multi-service event-driven system. Consolidate findings in `research.md`.
- [X] T008 Consolidate all research findings into `specs/001-phase-v-contracts/research.md`.
- [X] T009 Update `specs/001-phase-v-contracts/plan.md` to resolve all `NEEDS CLARIFICATION` markers based on `research.md`.

---

## Phase 1: Foundational Setup (Across Layers)

**Purpose**: Project initialization and basic structure for the entire system.
**Goal**: A well-structured project ready for component-specific development.

- [X] T010 Create project root directory structure: `backend/`, `frontend/`, `infrastructure/`, `events/`, `agents/`, `tests/`, `.github/`.
- [X] T011 [P] Initialize `backend/` Python project with FastAPI dependencies. Create `backend/src/`.
- [X] T012 [P] Initialize `frontend/` project (OpenAI ChatKit UI setup, language based on research). Create `frontend/src/`.
- [X] T013 [P] Configure linting and formatting tools for `backend/` (`.flake8`, `pyproject.toml`).
- [X] T014 [P] Configure linting and formatting tools for `frontend/` (e.g., `.eslintrc.js`, `.prettierrc`).
- [X] T015 [P] Create base `events/schemas/` directory for event definitions.
- [X] T016 [P] Create base `infrastructure/helm/` and `infrastructure/k8s/` directories.
- [X] T017 Create initial `.gitignore` and `.dockerignore` files for the project root.
- [X] T018 Define common build and development environment configurations in a `docker-compose.yml` for local setup.

---

## Phase 2: Reconstructing Phase III (Application Layer - Core Chatbot & MCP)

**Purpose**: Implement the core AI-powered Todo chatbot and its MCP tools.
**Goal**: Functional Chat API and MCP tools persisting to PostgreSQL.

### Data Model & Persistence

- [X] T019 Define Task entity with SQLModel in `backend/src/models/task.py`. Attributes: `id`, `user_id`, `title`, `description`, `completed`, `timestamps`.
- [X] T020 Define Conversation entity with SQLModel in `backend/src/models/conversation.py`. Attributes: `id`, `user_id`, `timestamps`.
- [X] T021 Define Message entity with SQLModel in `backend/src/models/message.py`. Attributes: `id`, `conversation_id`, `role`, `content`, `timestamps`.
- [X] T022 Implement database connection and session management for Neon Serverless PostgreSQL in `backend/src/database.py`.
- [X] T023 Implement repository pattern for Task, Conversation, and Message entities in `backend/src/repositories/`.

### Chat API

- [X] T024 Develop FastAPI `POST /api/{user_id}/chat` endpoint in `backend/src/api/chat.py`.
- [X] T025 Implement logic to reconstruct conversation state from DB for the chat endpoint.
- [X] T026 Integrate OpenAI ChatKit UI `frontend/src/` with the FastAPI `backend/src/api/chat.py` endpoint.

### MCP Tools

- [ ] T027 Implement `add_task` MCP tool function in `backend/src/mcp_tools/task_tools.py`.
- [ ] T028 Implement `list_tasks` MCP tool function in `backend/src/mcp_tools/task_tools.py`.
- [ ] T029 Implement `update_task` MCP tool function in `backend/src/mcp_tools/task_tools.py`.
- [ ] T030 Implement `complete_task` MCP tool function in `backend/src/mcp_tools/task_tools.py`.
- [ ] T031 Implement `delete_task` MCP tool function in `backend/src/mcp_tools/task_tools.py`.
- [X] T032 Create the `MCP Server` entry point and integrate MCP tools in `backend/src/mcp_server.py`.

---

## Phase 3: Reconstructing Phase IV (Infrastructure & Kubernetes/Helm)

**Purpose**: Containerize services and establish local Kubernetes deployment using Helm.
**Goal**: System deployable on Minikube via Helm charts.

- [X] T033 [P] Create `Dockerfile` for `backend/` service in `backend/`.
- [X] T034 [P] Create `Dockerfile` for `frontend/` service in `frontend/`.
- [X] T035 [P] Create `Dockerfile` for `mcp_server/` (if separate from backend) in `backend/`.
- [X] T036 Create base Helm chart structure for `backend` service in `infrastructure/helm/backend/`.
- [X] T037 Create base Helm chart structure for `frontend` service in `infrastructure/helm/frontend/`.
- [X] T038 Create base Helm chart structure for `mcp-server` service in `infrastructure/helm/mcp-server/`.
- [X] T039 Configure Helm `Values.yaml` for `backend` service to allow replica count, resource limits, and environment config.
- [X] T040 Configure Helm `Values.yaml` for `frontend` service to allow replica count, resource limits, and environment config.
- [X] T041 Configure Helm `Values.yaml` for `mcp-server` service to allow replica count, resource limits, and environment config.
- [X] T042 Create Kubernetes `ConfigMap` and `Secret` templates for environment configuration for all services in `infrastructure/k8s/`.
- [X] T043 Integrate `ConfigMap` and `Secret` into Helm charts for all services.
- [X] T044 (Agent Task) Use Docker AI Agent (Gordon) to optimize `Dockerfile`s for `backend/` and `frontend/`. (Generates reusable artifact)
- [X] T045 (Agent Task) Use `kubectl-ai` to generate initial Kubernetes manifests for `backend`, `frontend`, `mcp-server` from existing Docker images/Helm definitions in `infrastructure/k8s/`. (Generates reusable artifact)

---

## Phase 4: Phase V Architectural Evolution (Eventing Layer, Dapr)

**Purpose**: Integrate Kafka and Dapr to enable event-driven architecture.
**Goal**: Services communicate via Dapr/Kafka events, supporting multi-service extensibility.

### Kafka Integration

- [X] T046 Define `task.created` event schema (e.g., JSON Schema/Avro) in `events/schemas/task_created.json`.
- [X] T047 Define `task.updated` event schema (e.g., JSON Schema/Avro) in `events/schemas/task_updated.json`.
- [X] T048 Define `task.completed` event schema (e.g., JSON Schema/Avro) in `events/schemas/task_completed.json`.
- [X] T049 Define `task.deleted` event schema (e.g., JSON Schema/Avro) in `events/schemas/task_deleted.json`.
- [X] T050 Set up Kafka cluster (e.g., local Kafka with Docker Compose or Minikube add-on) for development.
- [X] T051 Configure Kafka topics for `task.created`, `task.updated`, `task.completed`, `task.deleted` with versioning. (Conceptual: todo.task.created.v1, etc.)

### Dapr Integration

- [X] T052 Install and configure Dapr CLI and runtime for local development. (Manual host setup)
- [X] T053 Create Dapr component configuration for Pub/Sub with Kafka in `infrastructure/dapr/pubsub-kafka.yaml`.
- [X] T054 Inject Dapr sidecar into `backend/` service Kubernetes deployment (Helm chart modification).
- [X] T055 Inject Dapr sidecar into `frontend/` service Kubernetes deployment (Helm chart modification).
- [X] T056 Modify `backend/` service to emit `task.created` event via Dapr Pub/Sub after DB commit in `backend/src/events/task_publisher.py`.
- [X] T057 Modify `backend/` service to emit `task.updated` event via Dapr Pub/Sub after DB commit in `backend/src/events/task_publisher.py`.
- [X] T058 Modify `backend/` service to emit `task.completed` event via Dapr Pub/Sub after DB commit in `backend/src/events/task_publisher.py`.
- [X] T059 Modify `backend/` service to emit `task.deleted` event via Dapr Pub/Sub after DB commit in `backend/src/events/task_publisher.py`.
- [X] T060 Create a new `task-activity-service` in `backend/src/services/task_activity_service.py` to consume all `task.*` events via Dapr Pub/Sub (for audit/logging).
- [X] T061 Create Dockerfile and Helm chart for `task-activity-service` in `infrastructure/helm/task-activity-service/`.
- [X] T062 Ensure event consumers (e.g., `task-activity-service`) are idempotent and tolerate message retries.
- [X] T063 Implement Dead-Letter Queue (DLQ) mechanism for Kafka consumers via Dapr if not handled automatically.

---

## Phase 5: AI Agent Operations & Reusability

**Purpose**: Define and enable agents for various development and operations tasks, ensuring reusability and adherence to contracts.
**Goal**: Agents effectively generate artifacts and manage workflows within defined boundaries.

- [X] T064 (Agent Task) Create a Code Generation Agent that generates boilerplate code for new services based on defined event schemas and API contracts. (Generates reusable agent)
- [X] T065 (Agent Task) Create an Infrastructure Provisioning Agent that can generate Helm charts and Kubernetes manifests from high-level descriptions. (Generates reusable agent)
- [X] T066 (Agent Task) Develop a Testing Agent that generates unit, integration, and E2E tests based on API contracts and event flows. (Generates reusable agent)
- [X] T067 Define clear boundaries for agent authority, especially regarding architectural changes (e.g., agent MUST request human approval for merging services).
- [X] T068 Document how generated agents can be reused in future phases or for different services.

---

## Phase 6: Validation & Testing

**Purpose**: Ensure functional correctness, infrastructure reliability, scalability, and resilience of the entire system.
**Goal**: All components are validated, and the system meets its NFRs and deployment guarantees.

- [X] T069 Develop comprehensive unit tests for `backend/` services (FastAPI, MCP tools, repositories) in `backend/tests/unit/`.
- [X] T070 Develop comprehensive unit tests for `frontend/` components in `frontend/tests/unit/`.
- [ ] T071 Develop integration tests for `backend/` Chat API and MCP tools against Neon Serverless PostgreSQL in `backend/tests/integration/`.
- [ ] T072 Develop integration tests for Kafka and Dapr Pub/Sub event flows in `backend/tests/integration/event_flows.py`.
- [ ] T073 Develop end-to-end tests for the entire system deployed on Minikube (`tests/e2e/minikube_deploy.py`).
- [ ] T074 Develop end-to-end deployment tests for target cloud environments (AKS/GKE/OKE) using CI/CD pipelines (`tests/e2e/cloud_deploy.py`).
- [ ] T075 Implement functional validation checkpoints for Phase III behavior (chat API, MCP tools) after event integration.
- [ ] T076 Implement infrastructure validation checks (Helm chart deployment, Kubernetes manifests, Dapr sidecar injection).
- [ ] T077 Implement scalability tests to verify horizontal scaling of all services under load.
- [ ] T078 Implement resilience checks, including simulating Kafka/Dapr failures and verifying retry/idempotency mechanisms.
- [ ] T079 Update `specs/001-phase-v-contracts/quickstart.md` with detailed instructions for setting up and validating the full system locally.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 0: Outline & Research**: No dependencies - can start immediately. BLOCKS all subsequent phases until `research.md` is complete and `plan.md` is updated.
- **Phase 1: Foundational Setup**: Depends on Phase 0 completion. BLOCKS all component-specific development.
- **Phase 2: Reconstructing Phase III**: Depends on Phase 1 completion. Foundational application logic.
- **Phase 3: Reconstructing Phase IV**: Depends on Phase 1 completion. Foundational infrastructure logic. Can run in parallel with Phase 2 for initial component setup but later integration points will require some Phase 2 components.
- **Phase 4: Phase V Architectural Evolution**: Depends on Phase 2 and Phase 3 completion. Integrates eventing and Dapr.
- **Phase 5: AI Agent Operations & Reusability**: Can begin once initial system components are defined and deployed (Phase 3). Iterative development.
- **Phase 6: Validation & Testing**: Depends on completion of all implementation phases (Phase 2, 3, 4) and initial agent setup (Phase 5 for agent-generated tests).

### Within Each Phase

- **Research tasks**: Can run in parallel initially. Consolidated in `research.md`.
- **Foundational tasks**: Many parallelizable [P] tasks for different files.
- **Application Layer**: Data models → Repositories → API endpoints/MCP tools.
- **Infrastructure Layer**: Dockerfiles → Helm Charts → Kubernetes manifests.
- **Eventing Layer**: Event schemas → Kafka setup → Dapr configuration → Dapr sidecar injection → Event producers/consumers.
- **Testing**: Unit tests → Integration tests → E2E tests → Scalability/Resilience tests. Tests should be written before implementation (TDD approach where applicable).

### Parallel Opportunities

- Many tasks within Phase 1 (Foundational Setup) are parallelizable [P].
- Phase 2 (Reconstructing Phase III) and Phase 3 (Reconstructing Phase IV) can have significant parallel work, especially for defining separate service components and their containerization/Helm charts.
- Event schema definition (T046-T049) can be parallel.
- Dapr configuration (T052-T053) can be parallel.
- Test development can be parallel with implementation, following TDD.
- Different AI agent development tasks (T064-T066) can be parallel.

---

## Implementation Strategy

### Incremental Delivery & Layered Approach

1.  **Complete Phase 0 (Research)**: Resolve all technical unknowns and update `plan.md`.
2.  **Complete Phase 1 (Foundational Setup)**: Establish the basic project structure and configurations.
3.  **MVP 1 (Phase III Core)**: Focus on completing Phase 2 (Reconstructing Phase III) to get the core chatbot and MCP tools functional, deployed on Minikube (using basic Helm charts from Phase 3). Validate Phase III behavior.
4.  **MVP 2 (Phase IV Deployment)**: Complete Phase 3 (Reconstructing Phase IV) for full Minikube deployment of Phase III components. Validate local deployment.
5.  **MVP 3 (Phase V Eventing)**: Complete Phase 4 (Phase V Architectural Evolution) to integrate Kafka and Dapr. Validate event flows and idempotency.
6.  **Continuous Agent Integration**: Phase 5 (AI Agent Operations & Reusability) tasks should be integrated throughout other phases as reusable agents become relevant (e.g., Code Generation Agent helps with new service boilerplate).
7.  **Ongoing Validation & Testing**: Phase 6 (Validation & Testing) should be initiated early and run continuously throughout all implementation phases.

---

## Notes

-   **Agent Task**: Tasks marked `(Agent Task)` are intended to be executed or assisted by AI agents (e.g., Docker AI Agent, kubectl-ai, kagent).
-   **Generates reusable artifact/agent**: Tasks marked `(Generates reusable artifact)` or `(Generates reusable agent)` produce components or agents that can be utilized in future development cycles.
-   Prioritize resolving `NEEDS CLARIFICATION` items before initiating concrete implementation.
-   Adhere strictly to the defined contracts in `spec.md` and principles in `constitution.md` throughout all tasks.
-   Leverage existing tools and frameworks where possible to avoid re-inventing the wheel.
