# Google Gemini — using Gemini with this kit

**Version: 1.3.2 — December 2026**

This kit can use **Google Gemini** as one of its live-model options, with the
buyer's own API key. Gemini is Google's hosted model — it runs on Google's
servers, not on your computer. The offline demo in this kit still works with
no key and no internet connection.

## What Gemini can do

- **Multimodal:** it can work with text and images together, not just text.
- **Long context:** it can take in very long documents and conversations
  in a single request.
- **Fast:** Gemini 3.8 Flash is built for quick replies at low cost — 1,048,576-token context, up to 64,000 tokens of output, and multimodal text, image, audio, and video input.
- It is a large hosted frontier model, so its answers are generally
  stronger than a small local model's — and its costs are yours, with
  Google, under your own account.

> No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

## Models and pricing (Dec 2026)

- **Gemini 3.8 Flash** (default) — `gemini-3.8-flash`: 1,048,576-token
  context window, up to 64,000 tokens of output. Multimodal input: text,
  image, audio, and video. Intro pricing $0.75 / $3.75 per 1M tokens
  (input / output), rising to $1.50 / $7.50 after 31 Dec 2026.
- **Gemini 3 Pro** (pro option) — `gemini-3-pro`: the stronger model for
  harder tasks. $1.25 / $5.00 per 1M tokens (input / output), with a
  2M-token context window for paid customers.
- **Gemini 3 Flash Preview** — $0.50 / $3.00 per 1M tokens
  (input / output), 1M-token context.

## How this kit uses Gemini

1. Get your **own** API key from **Google AI Studio**
   (https://aistudio.google.com/app/apikey) — free to create, under
   your own Google account. No key is included in this kit.
2. Set it for that session only — never put it in a file or in code:
   ```
   export GEMINI_API_KEY="AIza..."
   python3 assistant.py
   ```
   On Windows (PowerShell): `$env:GEMINI_API_KEY="AIza..."`
3. The kit calls Gemini's `generateContent` endpoint with your key:
   `POST https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent`
4. The model used is `gemini-3.8-flash` by default. Change it in
   `config.json` (`"gemini_model"`) — for example to the pro option
   `gemini-3-pro` (`"gemini_pro_model"`), or another Gemini model
   name Google lists in AI Studio. The base URL is
   `https://generativelanguage.googleapis.com/v1beta`.

Example request shape (what the kit sends):

```json
{
  "contents": [
    {"role": "user", "parts": [{"text": "Hello"}]}
  ],
  "generationConfig": {"temperature": 0.7}
}
```

The key is sent in the `x-goog-api-key` header. Only your question goes
to Google; your persona and memory files stay on your computer unless
you choose to include them (they are part of the system prompt the kit
sends, as with any live provider).

## Example config

Copy `config.example.json` to `config.json` and edit it. The Gemini
section is a placeholder only — the `api_key` is always empty here:

```json
"gemini": {
  "api_key": "",
  "model": "gemini-3.8-flash",
  "pro_model": "gemini-3-pro",
  "endpoint": "https://generativelanguage.googleapis.com/v1beta"
}
```

**Never put a real key in a config file.** Set `GEMINI_API_KEY` in your
environment instead. The kit never reads a key from a config file.

## Honest limits

- **This kit does not beat Gemini on raw capability, model size, or
  scale.** Gemini is a far bigger system, built by a far bigger team.
  What this kit offers is a small, simple, readable starter you own:
  an offline demo with no subscription, a one-off price, and the choice
  of provider — OpenAI, Anthropic, or Gemini — with your own key.
- Live answers cost whatever Google charges under your account. Check
  Google's pricing and set a spending limit before you use it a lot.
- Gemini needs the internet. Without a key (or without a connection),
  the kit runs in offline mode with built-in replies.
- Answers can be wrong. Check anything important — health, money, or
  legal matters — with a professional.
- Keep your key secret. Never paste it into a chat, email, or a shared
  file. Never commit it to GitHub. If a key leaks, revoke it in Google
  AI Studio and make a new one.
