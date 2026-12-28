#!/usr/bin/env python3
"""
Xgo AI Assistant Starter Kit
---------------------------------
A small, original personal-AI-assistant starter template, inspired by
the idea of a helpful assistant -- NOT a copy or clone of Margot, Muse,
or any Meta product.

What it does
- Reads an editable persona (PERSONA.md) and durable facts (MEMORY.md).
- Keeps a short conversation history for the current session only.
- If the buyer sets OPENAI_API_KEY, ANTHROPIC_API_KEY, or
  GEMINI_API_KEY, it calls that provider's chat API with their own
  key (their account, their costs). Gemini uses the
  generateContent endpoint — see GEMINI.md. Live use needs the
  buyer's own GEMINI_API_KEY, from Google AI Studio.
- Otherwise it runs in offline mode with built-in helpful replies,
  so it can be tried without a key and without spending anything.

What it does NOT do
- No sending files, no passwords, no real money, no trading.
- No access to the buyer's email, calendar, or accounts.
- It is a starter template. The buyer is responsible for their API
  costs, their API key safety, and for checking any answer it gives.

Requirements: Python 3.9+ and the standard library only.
No external packages are required.

Run it:
    python3 assistant.py

Set a key first (optional, for live mode):
    export OPENAI_API_KEY="sk-..."
    # or
    export ANTHROPIC_API_KEY="sk-ant-..."
    # or (Google Gemini — see GEMINI.md)
    export GEMINI_API_KEY="AIza..."

Edit PERSONA.md and MEMORY.md to make it yours. See README.md.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

VERSION = "1.3.2"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def read_text_file(name, default=""):
    """Read a small text file next to this script, or return a default."""
    path = os.path.join(BASE_DIR, name)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        return default


def load_config():
    """Load config.json if present, otherwise use config.example.json
    values as safe defaults. Never load a real API key from a file."""
    defaults = {
        "assistant_name": "My Assistant",
        "openai_model": "gpt-4o-mini",
        "anthropic_model": "claude-3-5-haiku-latest",
        "gemini_model": "gemini-3.8-flash",
        "gemini_pro_model": "gemini-3-pro",
        "temperature": 0.7,
        "max_history_messages": 10,
    }
    for name in ("config.json", "config.example.json"):
        path = os.path.join(BASE_DIR, name)
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    defaults.update(data)
                else:
                    print(f"Warning: config {name} is not a JSON object; using defaults.",
                          file=sys.stderr)
                break
            except (json.JSONDecodeError, OSError) as exc:
                print(f"Warning: could not read config {name} ({exc}); using defaults.",
                      file=sys.stderr)
                break
    # Validate numeric settings; a bad value must not crash the chat.
    try:
        defaults["temperature"] = float(defaults.get("temperature", 0.7))
    except (TypeError, ValueError):
        print("Warning: bad temperature in config; using 0.7.", file=sys.stderr)
        defaults["temperature"] = 0.7
    try:
        defaults["max_history_messages"] = max(1, int(defaults.get("max_history_messages", 10)))
    except (TypeError, ValueError):
        print("Warning: bad max_history_messages in config; using 10.", file=sys.stderr)
        defaults["max_history_messages"] = 10
    # Safety: never let a config file carry a real key into the code.
    defaults.pop("openai_api_key", None)
    defaults.pop("anthropic_api_key", None)
    defaults.pop("gemini_api_key", None)
    defaults.pop("api_key", None)
    return defaults


def build_system_prompt(persona, memory, assistant_name):
    """Build the system prompt from the buyer's own persona/memory."""
    parts = [
        "You are %s, a helpful personal assistant." % assistant_name,
        "Be warm, direct, and concise. Say when you do not know something.",
        "Do not ask for passwords, card details, or government IDs.",
        "Do not make purchases, move money, or send messages for the user.",
    ]
    if persona:
        parts.append("Your persona:\n" + persona)
    if memory:
        parts.append("Things to remember about the user:\n" + memory)
    return "\n\n".join(parts)


def demo_reply(user_text, assistant_name):
    """Built-in helpful replies for offline mode (no API key)."""
    text = user_text.lower().strip()

    if not text:
        return "I didn't catch that — could you say it again?"
    if any(w in text for w in ("hello", "hi", "hey", "good morning", "good afternoon")):
        return (
            "Hello! I'm %s, running in offline mode — no API key is set, "
            "so I'm using built-in replies. Try asking me to help plan "
            "your day, draft a short message, or make a list."
            % assistant_name
        )
    if "plan" in text or "today" in text or "schedule" in text:
        return (
            "Let's plan it simply: 1) the one thing that matters most today, "
            "2) two smaller jobs, 3) one break. Tell me the most important "
            "thing and I'll help you order the rest."
        )
    if "help" in text or "what can you do" in text:
        return (
            "In offline mode I can: chat, help you plan, draft short messages, "
            "make simple lists, and explain things. Set OPENAI_API_KEY, "
            "ANTHROPIC_API_KEY, or GEMINI_API_KEY for answers from your own "
            "provider account. Type /quit to stop, /clear to clear history."
        )
    if "list" in text:
        return (
            "Here's a starter list format you can use:\n"
            "- [ ] Most important\n- [ ] Next\n- [ ] Nice to have\n"
            "Tell me the items and I'll tidy them into that list."
        )
    if "thank" in text:
        return "You're welcome — happy to help."
    if "bye" in text or "goodbye" in text:
        return "Goodbye for now — type /quit when you're ready to stop."
    return (
        "Offline mode: I don't have an AI connection, so I can't give a "
        "full answer to that yet. Set an API key (see README.md) for "
        "answers with your own key, or ask me to help plan, draft, or list something."
    )


def call_openai(messages, config):
    """Call OpenAI's chat API with the buyer's own key. Returns text."""
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    payload = {
        "model": config.get("openai_model", "gpt-4o-mini"),
        "temperature": float(config.get("temperature", 0.7)),
        "messages": messages,
    }
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + api_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, IndexError,
            json.JSONDecodeError, ValueError, TimeoutError) as e:
        return "[Connected mode error: could not reach OpenAI (%s). Check your key and connection, or remove the key to return to offline mode.]" % e


def call_anthropic(messages, config):
    """Call Anthropic's messages API with the buyer's own key. Returns text."""
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        return None
    # Anthropic expects a system prompt separate from the messages.
    system = messages[0]["content"] if messages and messages[0]["role"] == "system" else ""
    chat_messages = [m for m in messages if m["role"] != "system"]
    payload = {
        "model": config.get("anthropic_model", "claude-3-5-haiku-latest"),
        "max_tokens": 1024,
        "temperature": float(config.get("temperature", 0.7)),
        "system": system,
        "messages": chat_messages,
    }
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        blocks = data.get("content", [])
        return "".join(b.get("text", "") for b in blocks).strip() or "[No text returned.]"
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, IndexError,
            json.JSONDecodeError, ValueError, TimeoutError, AttributeError) as e:
        return "[Connected mode error: could not reach Anthropic (%s). Check your key and connection, or remove the key to return to offline mode.]" % e


def call_gemini(messages, config):
    """Call Google's Gemini API with the buyer's own key. Returns text.

    Live use needs the buyer's own GEMINI_API_KEY, obtained free from
    Google AI Studio (https://aistudio.google.com). No key is included
    in this kit. See GEMINI.md for the endpoint and honest limits.
    """
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None
    model = config.get("gemini_model", "gemini-3.8-flash")
    # Gemini generateContent takes a contents list, not a messages list.
    # The system prompt is sent as an opening user message; Gemini's
    # first content must have role "user".
    contents = []
    for m in messages:
        role = "model" if m.get("role") == "assistant" else "user"
        contents.append({"role": role, "parts": [{"text": m.get("content", "")}]})
    payload = {
        "contents": contents,
        "generationConfig": {"temperature": float(config.get("temperature", 0.7))},
    }
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, IndexError,
            json.JSONDecodeError, ValueError, TimeoutError) as e:
        return ("[Connected mode error: could not reach Gemini (%s). Check your key "
                "and connection, or remove the key to return to offline mode.]" % e)


def get_reply(messages, config, assistant_name):
    """Connected mode if a key is set, otherwise offline mode."""
    if os.environ.get("OPENAI_API_KEY"):
        return call_openai(messages, config)
    if os.environ.get("ANTHROPIC_API_KEY"):
        return call_anthropic(messages, config)
    if os.environ.get("GEMINI_API_KEY"):
        return call_gemini(messages, config)
    user_text = messages[-1]["content"] if messages else ""
    return demo_reply(user_text, assistant_name)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Xgo AI Assistant Starter Kit — personal assistant template. "
                    "Offline mode works with no API key; set OPENAI_API_KEY, "
                    "ANTHROPIC_API_KEY, or GEMINI_API_KEY for live answers with your own key.")
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    parser.add_argument("--demo", action="store_true",
                        help="Run one demo exchange (hello / plan today) and exit, no chat loop.")
    parser.add_argument("--message", default=None, metavar="TEXT",
                        help="Ask one question and exit (no interactive chat loop).")
    parser.add_argument("--settings", action="store_true",
                        help="Show current settings and exit.")
    parser.add_argument("--privacy", action="store_true",
                        help="Show the privacy summary and exit.")
    args = parser.parse_args(argv)

    config = load_config()
    if args.settings:
        print("Settings (from config.json or config.example.json):")
        for key in ("assistant_name", "openai_model", "anthropic_model", "gemini_model", "temperature", "max_history_messages"):
            print(f"  {key}: {config.get(key)}")
        print("API keys are never read from a file — set OPENAI_API_KEY, ANTHROPIC_API_KEY, or GEMINI_API_KEY in your environment.")
        return 0
    if args.privacy:
        print("Privacy: works offline on your own device. No account, no tracking, nothing sent anywhere")
        print("unless you set your own API key — then only your question goes to your own provider.")
        print("History is kept in memory for this session only and is never saved to disk. See PRIVACY.md.")
        return 0
    assistant_name = config.get("assistant_name", "My Assistant")
    persona = read_text_file("PERSONA.md")
    memory = read_text_file("MEMORY.md")

    live = bool(os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")
                or os.environ.get("GEMINI_API_KEY"))
    mode = "Connected mode (your own API key)" if live else "Offline mode (no API key set)"
    print("%s — %s" % (assistant_name, mode))
    print("Type /help for commands, /quit to stop.")
    print()

    system_prompt = build_system_prompt(persona, memory, assistant_name)
    history = []  # in-session only; nothing is saved to disk
    max_history = int(config.get("max_history_messages", 10))

    # Non-interactive modes: --demo and --message. Useful for testing
    # and for buyers who want to try one question without a chat loop.
    if args.demo or args.message:
        demo_texts = ["hello", "help me plan today"] if args.demo else [args.message]
        for text in demo_texts:
            if not text or not text.strip():
                print("Error: --message needs some text. Example: python3 assistant.py --message \"hello\"")
                return 1
            history.append({"role": "user", "content": text})
            messages = [{"role": "system", "content": system_prompt}] + history
            reply = get_reply(messages, config, assistant_name)
            print(f"You: {text}")
            print(f"{assistant_name}: {reply}\n")
            history.append({"role": "assistant", "content": reply})
        return 0

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_text:
            continue
        if user_text in ("/quit", "/exit", "quit"):
            print("%s: Goodbye!" % assistant_name)
            break
        if user_text == "/help":
            print(
                "%s: Commands: /help, /clear (clear history), /settings (show settings), "
                "/privacy (privacy summary), /quit. "
                "Otherwise just chat. %s"
                % (assistant_name, "Connected mode is on." if live else "Offline mode is on — set an API key for answers with your own key.")
            )
            continue
        if user_text == "/settings":
            print("%s: Settings — model %s / %s / %s, temperature %s, history %s messages. %s"
                  % (assistant_name, config.get("openai_model"), config.get("anthropic_model"),
                     config.get("gemini_model"),
                     config.get("temperature"), config.get("max_history_messages"),
                     "Connected mode." if live else "Offline mode."))
            continue
        if user_text == "/privacy":
            print("%s: Privacy — offline on your device, no tracking, history in memory only, never saved. See PRIVACY.md." % assistant_name)
            continue
        if user_text == "/clear":
            history = []
            print("%s: History cleared." % assistant_name)
            continue

        history.append({"role": "user", "content": user_text})
        history = history[-max_history:]
        messages = [{"role": "system", "content": system_prompt}] + history
        reply = get_reply(messages, config, assistant_name)
        print("%s: %s\n" % (assistant_name, reply))
        history.append({"role": "assistant", "content": reply})
        history = history[-max_history:]


if __name__ == "__main__":
    sys.exit(main())
