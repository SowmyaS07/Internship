
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load API key from .env (override any stale environment value)
load_dotenv(Path(__file__).resolve().parent / ".env", override=True)

API_KEY = os.getenv("GEMINI_API_KEY")

ERROR_LOG_PATH = Path(__file__).resolve().parent / "error.log"


def _log_error(prefix, exc):
    message = f"{datetime.now().isoformat(timespec='seconds')} {prefix} {type(exc).__name__}: {exc}"
    print(prefix, exc, flush=True)
    try:
        with ERROR_LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(message + "\n")
    except OSError:
        pass

MODEL_NAME = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """
You are a friendly and helpful AI chatbot.

Instructions:
1. Answer in simple and clear language.
2. Be polite and respectful.
3. Give accurate information.
4. If you do not know something, admit it.
5. Do not invent facts.
"""


client = genai.Client(api_key=API_KEY) if API_KEY else None


# Extract text from a message in either {"content": ...} or {"parts": [{"text": ...}]} format
def _get_message_text(message):

    if "content" in message:
        return message["content"]

    parts = message.get("parts") or []
    return "".join(part.get("text", "") for part in parts if isinstance(part, dict))


# Convert database messages into Gemini format
def format_messages(messages):

    formatted = []

    for message in messages:

        formatted.append({
            "role": message["role"],
            "parts": [
                {"text": _get_message_text(message)}
            ]
        })

    return formatted


# Rule-based fallback
def fallback_response(message):

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"

    elif "how are you" in message:
        return "I'm doing well! How can I assist you?"

    elif "your name" in message:
        return "I'm your Day 13 AI chatbot."

    elif "bye" in message:
        return "Goodbye! Have a great day."

    else:
        return "I'm currently running in rule-based mode. Please add a Gemini API key to enable AI responses."


# Generate normal AI response
def generate_response(messages):

    if client is None:
        return fallback_response(_get_message_text(messages[-1]))

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=format_messages(messages),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=512
            )
        )

        if response.text:
            return response.text

        return "I couldn't generate a response. Please try again."

    except Exception as e:

        _log_error("Gemini API Error:", e)

        return "Sorry, I'm unable to respond right now. Please try again later."


# Generate streaming AI response
def generate_stream(messages):

    if client is None:
        yield fallback_response(_get_message_text(messages[-1]))
        return

    try:

        stream = client.models.generate_content_stream(
            model=MODEL_NAME,
            contents=format_messages(messages),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7,
                max_output_tokens=512
            )
        )

        received_text = False

        for chunk in stream:

            if chunk.text:
                received_text = True
                yield chunk.text

        if not received_text:
            yield "I couldn't generate a response. Please try again."

    except Exception as e:

        _log_error("Gemini Streaming Error:", e)

        yield "Sorry, something went wrong while generating the response."
