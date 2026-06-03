# WhatsApp AI Concierge

Consent-based WhatsApp assistant built with FastAPI, Meta WhatsApp Cloud API, SQLite, and an Ollama-backed reply engine.

## Layout

- `app/` - FastAPI app, persistence, AI prompt and reply helpers
- `.planning/` - project context, requirements, roadmap, and state
- `requirements.txt` - Python dependencies
- `.env.example` - local environment template

## Local setup

1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and fill in the values.
4. Run `uvicorn app.main:app --reload --port 8000`.

## Environment

- `VERIFY_TOKEN`: Meta webhook verification token
- `WHATSAPP_TOKEN`: Meta access token
- `PHONE_NUMBER_ID`: Meta WhatsApp phone number ID
- `AI_PROVIDER`: keep set to `ollama`
- `OLLAMA_URL`: Ollama generate endpoint
- `OLLAMA_MODEL`: model name to use
- `DATABASE_URL`: SQLite path or another SQLModel-compatible URL

## Webhook flow

- `GET /webhook` verifies Meta's challenge
- `POST /webhook` accepts incoming messages
- `START`, `YES`, or `I AGREE` opts the user in
- `DELETE MY DATA` removes stored profile and message history
- `LOCATION: <text>` stores user-provided location text only

## Notes

The starter is intentionally small. It keeps the code path focused on consent, local persistence, and one working AI provider so the repo stays easy to extend.
