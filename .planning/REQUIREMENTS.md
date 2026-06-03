# Requirements: WhatsApp AI Concierge

**Defined:** 2026-06-03
**Core Value:** Deliver helpful WhatsApp replies while keeping consent, user control, and data deletion first.

## v1 Requirements

### Foundation

- [ ] **SETUP-01**: A new contributor can install dependencies and run the app from the repository root with the documented commands.
- [ ] **SETUP-02**: The repository keeps only the files needed to develop and run the starter, with the extra wrapper folder removed.

### Webhook

- [ ] **WEB-01**: The app responds to Meta webhook verification requests and exposes a basic health response at `/`.
- [ ] **WEB-02**: Incoming webhook payloads that contain messages are accepted without crashing on empty or malformed envelopes.

### Consent

- [ ] **CONS-01**: The user can opt in to personalization by sending `START`, `YES`, or `I AGREE`.
- [ ] **CONS-02**: The user is told to opt in before any stored profile data or personalized reply behavior is used.
- [ ] **CONS-03**: The user can delete all stored profile data and message history with `DELETE MY DATA`.

### Memory

- [ ] **DATA-01**: The app stores user profile data and recent chat history in SQLite by default.
- [ ] **DATA-02**: The app stores only user-provided location text when a message starts with `LOCATION:`.

### Replies

- [ ] **AI-01**: The assistant generates replies from the configured local AI provider using the consented profile and recent context.
- [ ] **AI-02**: If the AI provider is unavailable or misconfigured, the assistant returns a safe fallback instead of crashing.

## v2 Requirements

### Providers

- **PROV-01**: Add support for additional AI providers after the Ollama path is stable.

## Out of Scope

| Feature | Reason |
|---------|--------|
| Gemini/OpenAI provider support in v1 | Not implemented in the actual code path; keep the starter focused on one working provider first. |
| Automated scraping or enrichment | Conflicts with the consent-first model. |
| Customer account system | WhatsApp identity is enough for this starter. |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| SETUP-01 | Phase 1 | Pending |
| SETUP-02 | Phase 1 | Pending |
| WEB-01 | Phase 2 | Pending |
| WEB-02 | Phase 2 | Pending |
| CONS-01 | Phase 2 | Pending |
| CONS-02 | Phase 2 | Pending |
| CONS-03 | Phase 2 | Pending |
| DATA-01 | Phase 3 | Pending |
| DATA-02 | Phase 3 | Pending |
| AI-01 | Phase 4 | Pending |
| AI-02 | Phase 4 | Pending |

**Coverage:**
- v1 requirements: 11 total
- Mapped to phases: 11
- Unmapped: 0

---
*Requirements defined: 2026-06-03*
*Last updated: 2026-06-03 after initial bootstrap*
