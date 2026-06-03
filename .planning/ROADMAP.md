# Roadmap: WhatsApp AI Concierge

## Overview

Turn the downloaded starter into a clean repository-root project, then harden the webhook, consent gate, persistence, and reply flow so future work starts from a stable base.

## Phases

- [ ] **Phase 1: Repo Foundation** - flatten the layout, add repo hygiene, and confirm the app runs from the root.
- [ ] **Phase 2: Webhook and Consent** - verify webhook traffic, handle consent, and support data deletion.
- [ ] **Phase 3: Storage and Memory** - persist profiles and chat history, and load recent context for replies.
- [ ] **Phase 4: AI Replies and Validation** - generate context-aware replies through Ollama and harden the fallback path.

## Phase Details

### Phase 1: Repo Foundation
**Goal**: Make the starter a clean repository-root project with documented local setup and no redundant wrapper folder.
**Depends on**: Nothing (first phase)
**Requirements**: [SETUP-01, SETUP-02]
**Success Criteria** (what must be TRUE):
  1. The repository root contains the runnable app package, planning docs, and dependency files.
  2. The nested starter wrapper is removed so there is one obvious project root.
  3. A contributor can follow the README and start the app locally from the root.
**Plans**: 2 plans

Plans:
- [ ] 01-01: Flatten the starter into the repository root and add hygiene files.
- [ ] 01-02: Verify the bootstrap instructions and git remote setup.

### Phase 2: Webhook and Consent
**Goal**: Accept Meta webhook traffic safely and keep personalization behind explicit consent.
**Depends on**: Phase 1
**Requirements**: [WEB-01, WEB-02, CONS-01, CONS-02, CONS-03]
**Success Criteria** (what must be TRUE):
  1. `/` returns a simple health response.
  2. `GET /webhook` validates Meta's challenge only when the verify token matches.
  3. Incoming messages do not crash the app when the webhook envelope is empty or malformed.
  4. Users must opt in before the assistant personalizes replies.
  5. `DELETE MY DATA` clears stored profile and chat history.
**Plans**: 2 plans

Plans:
- [ ] 02-01: Harden webhook parsing and consent handling.
- [ ] 02-02: Polish the delete-data path and user-facing responses.

### Phase 3: Storage and Memory
**Goal**: Persist profile and conversation state, then read it back into future replies.
**Depends on**: Phase 2
**Requirements**: [DATA-01, DATA-02]
**Success Criteria** (what must be TRUE):
  1. User profile details survive across requests in SQLite.
  2. Recent chat history is read back into the reply prompt.
  3. `LOCATION:` messages save only the user-provided location text.
**Plans**: 2 plans

Plans:
- [ ] 03-01: Tighten the SQLite profile and log workflow.
- [ ] 03-02: Keep recent conversation context stable and readable.

### Phase 4: AI Replies and Validation
**Goal**: Generate context-aware replies through Ollama and make the failure mode predictable.
**Depends on**: Phase 3
**Requirements**: [AI-01, AI-02]
**Success Criteria** (what must be TRUE):
  1. The reply engine uses the consented profile and recent context.
  2. If Ollama or its config is missing, the webhook returns a safe fallback instead of crashing.
  3. The docs clearly describe the supported runtime and environment variables.
**Plans**: 2 plans

Plans:
- [ ] 04-01: Wire the reply helper to the consented profile and context.
- [ ] 04-02: Harden local fallback behavior and document the supported runtime.

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Repo Foundation | 0/2 | Not started | - |
| 2. Webhook and Consent | 0/2 | Not started | - |
| 3. Storage and Memory | 0/2 | Not started | - |
| 4. AI Replies and Validation | 0/2 | Not started | - |
