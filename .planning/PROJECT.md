# WhatsApp AI Concierge

## What This Is

A consent-based WhatsApp assistant for a business or service that wants to answer users with a small, trustworthy AI concierge. The starter is built on FastAPI, Meta WhatsApp Cloud API, SQLite, and a single local Ollama reply path. It is intentionally small so the repository stays easy to extend without carrying extra scaffolding.

## Core Value

Deliver helpful WhatsApp replies while keeping consent, user control, and data deletion first.

## Requirements

### Validated

- Consent-gated messaging flow exists in the starter.
- User profile and message log storage exists in SQLite.
- The reply engine is currently scoped to Ollama.

### Active

- [ ] Flatten the repository into a clean root-level project.
- [ ] Keep the documented setup aligned with the actual code path.
- [ ] Harden webhook and fallback behavior so the starter is stable to extend.

### Out of Scope

- Gemini/OpenAI provider support for now - the code path is intentionally Ollama-only.
- Scraping or enriching user data from external sources - the assistant should only use user-provided or consented data.
- A web dashboard or front-end - this project is WhatsApp-first.

## Context

The downloaded starter already has a working FastAPI webhook, a SQLite-backed profile and message log model, and helper modules for WhatsApp sending and reply generation. The main cleanup goal is to turn that nested starter folder into a clean repository root so future work starts from a predictable layout.

## Constraints

- **Consent model**: do not personalize until the user opts in - privacy is part of the product promise.
- **Tech stack**: FastAPI, SQLModel, requests, and Ollama - keep the stack lightweight and easy to run locally.
- **Data handling**: only store what the user shares or explicitly approves - avoids trust and compliance drift.
- **Repository shape**: the repo should be usable from the top level - reduces onboarding friction.

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Keep the reply path Ollama-only for now | The actual code path already supports one working provider and the starter stays simpler | Pending |
| Use SQLite as the default local store | Works well for a small starter and requires no extra services | Pending |
| Keep consent mandatory before personalization | Trust and data control are central to the product | Pending |
| Flatten the nested starter folder into the repo root | Makes the repository easier to open, run, and extend | Pending |

---
*Last updated: 2026-06-03 after initial bootstrap*
