# AGENT.md

## Guardian Development Guide

Guardian is an AI-powered operations framework built around PydanticAI. The long-term goal is to create a collection of specialized AI agents that can observe, analyze, and eventually assist in managing complex systems such as Kubernetes clusters, home labs, and distributed applications.

The project values correctness, maintainability, and clear architecture over rapid feature development.

---

## Design Philosophy

Favor simple, composable components.

Every module should have a single responsibility.

Avoid large classes and deeply nested inheritance hierarchies.

Prefer composition over inheritance.

When in doubt, make the design simpler.

---

## Typing

Use Python type hints everywhere.

Use Pydantic models for all structured data crossing module boundaries.

Avoid returning dictionaries where a typed model is appropriate.

Public functions should always have explicit type annotations.

---

## Project Organization

Keep responsibilities separated.

* `main.py` contains the CLI.
* `agent.py` creates AI agents.
* `models.py` contains shared Pydantic models.
* `tools/` contains integrations with external systems.
* `services/` contains business logic.
* `prompts.py` contains reusable prompts.
* `config.py` manages configuration.

Business logic should never live inside tools.

The AI agent should orchestrate work rather than implement business rules.

---

## Tools

Tools should:

* perform one task
* be deterministic
* be independently testable
* avoid side effects unless explicitly intended

Read-only tools are preferred.

Mutating tools should require explicit user intent.

---

## AI Agents

Agents should focus on reasoning and orchestration.

Agents should not duplicate functionality already implemented in services.

Whenever possible:

Agent → Service → Tool

rather than

Agent → Tool

---

## Testing

New functionality should include tests.

Prefer small unit tests over large integration tests.

Mock external systems whenever practical.

---

## Documentation

Document architectural decisions.

Keep README.md current.

Use Markdown for all documentation.

Prefer diagrams when they improve understanding.

---

## Logging

Use structured logging.

Log meaningful events rather than verbose implementation details.

Avoid print() outside of examples and prototypes.

---

## Code Style

Keep functions short.

Prefer readable code over clever code.

Avoid unnecessary abstractions.

Remove dead code.

Follow Ruff formatting recommendations.

---

## Dependencies

Add dependencies only when they provide significant value.

Prefer mature, well-maintained libraries.

Avoid unnecessary frameworks.

---

## Future Direction

Guardian is intended to evolve into a framework for building specialized AI agents.

Possible future capabilities include:

* Kubernetes operations
* Observability
* Prometheus
* Loki
* OpenTelemetry
* Docker
* Home Assistant
* GitHub
* Documentation generation
* Autonomous monitoring
* Multi-agent coordination

Design today's code so these capabilities can be added without major refactoring.
