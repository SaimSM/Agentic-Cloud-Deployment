<!--
Sync Impact Report:
Version change: 0.0.0 (initial) -> 1.0.0
List of modified principles: All new
Added sections: Architectural Constraints, Development Workflow
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md: ⚠ pending (Constitution Check section might need alignment with new principles)
- .specify/templates/spec-template.md: ⚠ pending (No mandatory sections or constraints added/removed by constitution, but alignment should be reviewed)
- .specify/templates/tasks-template.md: ⚠ pending (Task categorization might need to reflect new principle-driven task types)
- .gemini/commands/sp.adr.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.analyze.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.checklist.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.clarify.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.constitution.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.git.commit_pr.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.implement.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.phr.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.plan.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.reverse-engineer.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.specify.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.tasks.toml: ✅ updated (Reviewed, no changes needed)
- .gemini/commands/sp.taskstoissues.toml: ✅ updated (Reviewed, no changes needed)
Follow-up TODOs: None
-->
# Advanced Cloud-Native Evolution Constitution

## Core Principles

### I. Spec-Driven Development (SDD)
Every feature, enhancement, and fix MUST originate from a clear, formal specification. No manual coding is permitted; all work MUST be generated and executed by agents. This ensures consistency, reproducibility, and adherence to architectural principles.

### II. Event-Driven Architecture
The system MUST adopt an event-driven architecture to facilitate loose coupling, scalability, and resilience. Kafka MUST be used as the primary messaging backbone for inter-service communication and event propagation.

### III. Cloud-Native & Abstraction
The system MUST be designed for deployment on leading cloud providers (AKS / GKE / OKE). Dapr MUST be utilized as an abstraction layer to standardize common building blocks (e.g., state management, pub/sub, service invocation) and promote portability across environments.

### IV. Multi-Service Extensibility
The architecture MUST inherently support multi-service extensibility. New services and functionalities should be easily integrated without requiring significant modifications to existing components, leveraging event-driven patterns and Dapr capabilities.

### V. Statelessness & Scalability
All services and components MUST remain stateless to ensure horizontal scalability and resilience. Any persistent state MUST be delegated to dedicated data stores. The system MUST be designed to scale efficiently under varying loads.

### VI. Reusable Infrastructure & Backward Compatibility
All infrastructure components and deployment artifacts MUST be reusable and parameterized for different environments. Critical behavior and functionality established in Phase III (AI-Powered Todo Chatbot) and Phase IV (Local Kubernetes Deployment) MUST remain intact and fully supported.

## Architectural Constraints

### Technology Stack
- Messaging: Kafka
- Abstractions: Dapr
- Cloud Providers: AKS, GKE, OKE (target environments)
- Persistence: Neon Serverless PostgreSQL (for Phase III/IV compatibility)
- AI/ML: OpenAI Agents SDK (for Phase III/IV compatibility)

### Deployment Strategy
- Deployment MUST be orchestratable via Helm charts.
- AI-assisted DevOps workflows (kubectl-ai, kagent, Docker AI Agent) MUST be integrated where beneficial.

## Development Workflow

### Agentic Development
- All code generation, infrastructure provisioning, and deployment tasks MUST be performed by agents.
- The workflow MUST follow a continuous specification, planning, and task execution cycle.

### Compliance Review
- All proposed changes to the system MUST be reviewed against this constitution to ensure adherence to principles.
- Automated checks MUST be in place to validate adherence where feasible.

## Governance

This constitution serves as the foundational agreement for the Advanced Cloud-Native Evolution project. It supersedes all other conflicting practices or design choices.

### Amendment Procedure
Amendments to this constitution require a formal proposal, review by the principal architects, and unanimous consent from the core development team. All amendments MUST be versioned and documented with rationale.

### Versioning Policy
This constitution adheres to semantic versioning (MAJOR.MINOR.PATCH).
- MAJOR version increments for backward-incompatible principle changes or removals.
- MINOR version increments for new principle additions or significant expansions of existing guidance.
- PATCH version increments for clarifications, wording improvements, or typo fixes.

### Compliance Review
Regular audits and reviews of the system's design and implementation MUST be conducted to ensure continuous compliance with these stated principles. Non-compliance MUST trigger a remediation plan.

**Version**: 1.0.0 | **Ratified**: 2026-02-04 | **Last Amended**: 2026-02-04