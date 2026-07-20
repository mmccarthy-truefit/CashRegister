# CONVENTIONS.md

Project-specific and organizational conventions for LLM coding agents working in this repository.
These complement the behavioral guidelines in [AGENTS.md](./AGENTS.md).

---

## Architecture

This project follows a strict client-server separation:

- **Server**: a REST API that owns all business logic, file parsing, and change calculation. It exposes endpoints the client calls over HTTP.
- **Client**: a separate UI layer responsible only for rendering and user interaction. It contains no business logic.

The agent must never collapse both layers into a single file (e.g., a self-contained HTML file with embedded logic), even when the requirements seem simple enough to warrant it.
