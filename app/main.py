import os
from typing import Any, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request

from app.ai import generate_reply
from app.db import add_log, delete_user_data, get_or_create_user, init_db, recent_context, save_user
from app.whatsapp import send_text

load_dotenv()

app = FastAPI(title="WhatsApp AI Concierge")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "change_me")
CONSENT_TRIGGERS = {"start", "yes", "i agree"}
DELETE_COMMAND = "delete my data"
LOCATION_PREFIX = "location:"


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/")
def root() -> dict[str, str]:
    return {"status": "ok", "service": "WhatsApp AI Concierge"}


@app.get("/webhook")
def verify_webhook(request: Request):
    params = request.query_params
    if params.get("hub.mode") == "subscribe" and params.get("hub.verify_token") == VERIFY_TOKEN:
        return int(params.get("hub.challenge", "0"))
    raise HTTPException(status_code=403, detail="Verification failed")


def extract_incoming_message(data: dict[str, Any]) -> Optional[tuple[str, Optional[str], str]]:
    try:
        entry = data["entry"][0]["changes"][0]["value"]
        messages = entry.get("messages", [])
        if not messages:
            return None

        msg = messages[0]
        wa_id = msg["from"]
        text = msg.get("text", {}).get("body", "").strip()
        contacts = entry.get("contacts", [])
        name = contacts[0].get("profile", {}).get("name") if contacts else None
        return wa_id, name, text
    except (KeyError, IndexError, TypeError, AttributeError):
        return None


def handle_text_message(wa_id: str, name: Optional[str], text: str) -> None:
    user = get_or_create_user(wa_id, name)
    lower = text.lower()

    if lower in CONSENT_TRIGGERS:
        user.consent = True
        save_user(user)
        send_text(
            wa_id,
            "Welcome! I'll personalize replies only using information you share. "
            "Send DELETE MY DATA anytime. How can I help you today?",
        )
        return

    if lower == DELETE_COMMAND:
        delete_user_data(wa_id)
        send_text(wa_id, "Done. Your stored profile and chat memory were deleted.")
        return

    if not user.consent:
        send_text(
            wa_id,
            "Hi! Reply START to allow me to remember basic preferences and personalize your experience. "
            "You can delete your data anytime.",
        )
        return

    if lower.startswith(LOCATION_PREFIX):
        user.location_text = text.split(":", 1)[1].strip()
        save_user(user)
        send_text(wa_id, f"Got it. I saved your provided location as: {user.location_text}")
        return

    add_log(wa_id, "user", text)
    context = recent_context(wa_id)
    reply = generate_reply(user, context, text)
    add_log(wa_id, "assistant", reply)
    send_text(wa_id, reply)


@app.post("/webhook")
async def receive_webhook(request: Request):
    try:
        data = await request.json()
    except ValueError:
        return {"ok": True}

    payload = extract_incoming_message(data)
    if not payload:
        return {"ok": True}

    wa_id, name, text = payload
    if not text:
        return {"ok": True}

    handle_text_message(wa_id, name, text)
    return {"ok": True}
