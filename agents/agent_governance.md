# Agent Governance: Authority and Reusability

This document defines the governance model for AI agents operating within the Advanced Cloud-Native Evolution project. It outlines the boundaries of their authority and provides guidelines for their reuse in future phases or projects.

## Agent Authority Boundaries

The principle of "least privilege" applies to all AI agents. Their authority is strictly limited to the capabilities defined in their respective definition documents (`code_generation_agent.md`, `infrastructure_provisioning_agent.md`, `testing_agent.md`).

### General Rules for All Agents

-   **Read-Only by Default**: Agents may read any project artifact (`spec.md`, `plan.md`, `constitution.md`, source code) for context.
-   **Write Access is Explicit**: Agents may only write or modify files within the scope of their defined tasks and outputs. For example, the Code Generation Agent writes `.py` files, while the Infrastructure Provisioning Agent writes `.yaml`, `Dockerfile`, and Helm chart files.
-   **No Direct Git Operations**: Agents MUST NOT perform `git` operations (commit, push, branch, merge). These actions are to be handled by the user or a dedicated Git agent under explicit user command.
-   **No Direct Production Access**: Agents MUST NOT have direct access to production environments. All deployments must go through the established CI/CD pipeline, with appropriate manual approvals for production stages.

### Architectural Boundaries

-   **CRITICAL**: Agents MUST NOT make architectural decisions or redesign the system. This authority is reserved for human architects and developers.
-   **Prohibited Actions**:
    -   Changing the primary technology stack (e.g., swapping FastAPI for Django, or Kafka for RabbitMQ).
    -   Altering the core architectural patterns (e.g., removing Dapr, changing from event-driven to monolithic).
    -   Merging or splitting services without explicit approval.
-   **Requesting Change**: If an agent determines that an architectural change is necessary to fulfill a task, it MUST halt execution, document its reasoning, and request human review and approval.

### Agent Collaboration

-   Agents can be invoked by other agents in a well-defined sequence (e.g., the DevOps Orchestration Agent).
-   The output of one agent can serve as the input for another (e.g., a `Dockerfile` from the Infrastructure Provisioning Agent is used to build an image).

## Reusability of Generated Agents

The agent definitions in this directory are designed to be reusable blueprints.

### How to Reuse Agents

1.  **Context Injection**: To reuse an agent in a new project or for a new service, provide it with the relevant context for that specific task. For example, to generate a new service:
    -   Provide the Code Generation Agent with the new service's API contracts and data models.
    -   Provide the Infrastructure Provisioning Agent with the new service's name, container image, and resource requirements.
    -   Provide the Testing Agent with the new service's user scenarios and API contracts.

2.  **Parameterization**: The agent definitions are high-level. The implementation of an agent that acts on these definitions should be parameterized. For example, a script that invokes a "Code Generation Agent" should take parameters like `model_schema`, `output_path`, etc.

3.  **Future Phases**: As the Advanced Cloud-Native Evolution project progresses, these agent definitions can be extended with new capabilities. For example, the Infrastructure Provisioning Agent could be enhanced to support a new cloud provider.

### Versioning

Agent definitions should be versioned alongside the project's source code. Any significant changes to an agent's persona, capabilities, or rules should be documented and reviewed.

### Example Reusability Workflow (Adding a New "Notification Service")

1.  **Specification**: A human developer creates `spec.md` for the new Notification Service.
2.  **Code Generation**: Invoke the **Code Generation Agent** with the spec to generate the boilerplate FastAPI code, Dapr event consumer logic, and data models.
3.  **Infrastructure**: Invoke the **Infrastructure Provisioning Agent** with the service name ("notification-service") to generate its `Dockerfile`, Helm chart, and Dapr component configuration.
4.  **Testing**: Invoke the **Testing Agent** with the spec to generate unit and integration tests for the new service.
5.  **CI/CD**: The existing CI/CD pipeline, which is designed to be generic, automatically picks up the new service, builds, tests, and deploys it.

This approach ensures that new services are created rapidly and consistently, adhering to the project's established standards and architecture.
