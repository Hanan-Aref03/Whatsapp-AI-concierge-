import os

import requests

AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

SYSTEM_RULES = """
You are a WhatsApp Personal AI Concierge for a legitimate business or service.
Be helpful, concise, warm, and practical.
Only personalize using information the user voluntarily gave or consented to store.
Never claim to know private data. Never request sensitive secrets.
If the user asks to delete data, confirm deletion.
""".strip()


def build_prompt(user, context: str, message: str) -> str:
    profile = (
        f"Name: {user.name or 'unknown'}\n"
        f"Language: {user.language}\n"
        f"Location user provided: {user.location_text or 'not provided'}\n"
        f"Preferences: {user.preferences or 'none'}"
    )
    return f"{SYSTEM_RULES}\n\nUser profile:\n{profile}\n\nRecent chat:\n{context}\n\nUser: {message}\nAssistant:"


def generate_reply(user, context: str, message: str) -> str:
    if AI_PROVIDER != "ollama":
        return "AI provider not configured yet. Set AI_PROVIDER=ollama and run Ollama locally."

    prompt = build_prompt(user, context, message)
    url = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    model = os.getenv("OLLAMA_MODEL", "gemma2:2b")

    try:
        response = requests.post(
            url,
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=60,
        )
        response.raise_for_status()
        return response.json().get("response", "Sorry, I could not generate a reply.").strip()
    except requests.RequestException:
        return "I could not reach the local AI model right now."
    except ValueError:
        return "The AI model returned an unreadable response."
