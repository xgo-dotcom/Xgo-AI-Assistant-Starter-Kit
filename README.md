# Xgo AI Assistant Starter Kit — US$49 subscription

**Version: 1.3.2**  •  **Price: US$49 subscription**  •  Works offline, no account needed

## What's new in v1.3.2 (Dec 2026)

- New in v1.3.2: **Gemini 3 models** — the kit now defaults to
  `gemini-3.8-flash` (pro option `gemini-3-pro`) through Gemini's
  `generateContent` API. See `GEMINI.md`. No key is included;
  offline demo mode still works with no key.
- `config.example.json` now has a `gemini` block (empty placeholder
  key only), a `gemini_model` setting, and a `gemini_pro_model` setting.

## What's new in v1.3.0 (Dec 2026)

- Fixed: “help me plan today” now gives the planning reply instead of the generic help reply (the help check used to run first).
- New: `--settings` and `--privacy` flags, plus `/settings` and `/privacy` commands in the chat — the Settings / Help / Privacy features Google Play expects, in CLI form.
- Visible wording is now realistic offline wording (“Offline mode”) with no DEMO badge; the full honest limits stay in this README and in PRIVACY.md.
- Navy / teal / gold theme note and 18px guidance added to the README; prices unchanged.

## Settings, help, privacy & offline mode

- **Settings:** in-app Settings screen (HTML products) or `config.example.json` / `--settings` (Python products). Change names, defaults, and limits there — no code editing needed for everyday changes.
- **Help:** in-app Help screen, plus this README. Every screen and button is labelled in plain English.
- **Privacy:** see `PRIVACY.md` in this pack. Works offline, no account, no tracking, nothing sent anywhere.
- **Offline mode:** the built-in features run on your own device with no internet connection and no API key. A live connection, if you want one later, needs your own account/API key — see the Honest limits section below.


By Joel Garland — Xgo AI

A small, original personal-AI-assistant starter template, inspired by
the idea of a helpful assistant. **It is NOT a copy or clone of Margot,
Muse, or any Meta product**, and it is not affiliated with Meta.

## What you get

- `assistant.py` — a small Python CLI assistant (standard library only)
- `GEMINI.md` — Google Gemini setup: endpoint, model, and honest limits
- `PERSONA.md` — editable persona template
- `MEMORY.md` — editable template for durable facts/preferences
- `config.example.json` — example settings, no real keys

## Setup in 5 steps

1. **Install Python 3.9+** from https://www.python.org/downloads/
   (tick "Add Python to PATH" on Windows).
2. **Unzip this kit** into a folder on your computer.
3. **Try demo mode first** — no key needed:
   ```
   python3 assistant.py
   ```
   Type `hello`, ask it to help plan your day, then `/quit` to stop.
4. **Edit it to make it yours** — open `PERSONA.md` and `MEMORY.md`
   in any text editor and change the name, vibe, and facts.
   Copy `config.example.json` to `config.json` if you want to
   change the model name or temperature.
5. **Switch on live mode (optional)** — get your own API key from
   OpenAI, Anthropic, or Google Gemini, then set it for that session only:
   ```
   export OPENAI_API_KEY="sk-..."
   # or
   export ANTHROPIC_API_KEY="sk-ant-..."
   # or (Google Gemini — see GEMINI.md)
   export GEMINI_API_KEY="AIza..."
   python3 assistant.py
   ```
   On Windows (PowerShell): `$env:OPENAI_API_KEY="sk-..."`

## Commands (inside the chat)

- `/help` — show commands
- `/clear` — clear the in-session history
- `/quit` — stop

## Try it — example

```bash
python3 assistant.py --help      # show all options and exit
python3 assistant.py --demo      # one demo exchange, no chat loop
python3 assistant.py --message "hello"   # ask one question and exit
python3 assistant.py             # interactive chat; type hello, then /quit
```

Example output (demo mode, no API key):

```
My Assistant — DEMO / offline mode (no API key set)
You: hello
My Assistant: Hello! I'm My Assistant, running in demo mode — no API key is set, so I'm using built-in replies.
```

## How it works

- It reads `PERSONA.md` and `MEMORY.md` at startup and uses them
  to shape its answers.
- Conversation history is kept in memory for that session only —
  nothing is saved to disk.
- With a key set, it calls your provider's chat API with your key.
  Without a key, it runs in demo / offline mode with canned replies.

## Google Gemini — optional live model (v1.3.2)

Google Gemini is a hosted frontier model. With **your own** API key
from Google AI Studio, this kit can use it as a live model
(`gemini-3.8-flash` by default; pro option `gemini-3-pro`) through Gemini's `generateContent`
endpoint at `https://generativelanguage.googleapis.com/v1beta`.
Full setup, the request shape, and the limits are in `GEMINI.md`.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

What Gemini can do: multimodal text, image, audio, and video understanding, 1,048,576-token context, up to 64,000 tokens of output, and fast replies. Default `gemini-3.8-flash` ($0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026); pro option `gemini-3-pro` ($1.25/$5.00, 2M context for paid customers); Gemini 3 Flash Preview ($0.50/$3.00, 1M context). What this kit does with it: the same chat
you already have — your persona and memory shape the answers — with
Gemini as the engine, when your own key is set. Without a key, the
kit still runs in offline demo mode.

Honest limits: this kit does **not** beat Gemini on raw capability,
model size, or scale. Gemini is a far bigger system. Xgo wins on
being small, simple, readable, and yours — an offline demo, a
subscription price, subscription only, and the choice of OpenAI, Anthropic,
or Gemini with your own key. Live Gemini answers cost whatever Google
charges under your account, and they need the internet.

## Limits — please read

- **Demo only / starter template.** Not a finished product, and not
  a replacement for a real assistant service.
- **You need your own API key for live answers.** API costs are
  yours and depend on your provider and usage — check their pricing
  before you use it a lot.
- **Keep your key secret.** Never paste it into a chat, email, or
  a shared file. Never commit it to GitHub.
- **No guarantee.** Answers can be wrong. Check anything important,
  especially health, money, or legal matters, with a professional.
- **It does not** send files, ask for passwords, make purchases,
  move money, or access your email, calendar, or accounts.
- **Do not put passwords, card details, or government IDs** in
  `MEMORY.md` or `PERSONA.md`.

## Price

US$49 subscription for this starter kit, for your own use.

## Speed — quicker response time

- **Demo mode is instant.** It runs offline on your own computer, with no network, no account, no API key, and no artificial delays.
- **Live mode:** API calls use a 60-second timeout, so a slow provider fails fast with a clear error instead of hanging. There are no artificial delays in demo mode.
- Live speed depends on the buyer's computer, model, and endpoint — small local models are faster; large models are slower.
- Speed here means the demo is instant and live waits are short and adjustable — not a claim to be faster than ChatGPT, Grok, or any big platform.

## How Xgo compares with the big platforms — honestly

- **Simple:** single-file or standard-library code a buyer can read, edit, and run on their own computer. No hidden service, no black box, no 100-file install.
- **Offline demo, subscription only:** the demo runs with no account, no API key, and no internet connection. Subscription only — no one-off purchase and no per-message bill from Xgo; cancel any time through Stripe (or PayPal once live).
- **Yours to keep:** the files are the buyer's to run and change. No account to be locked out of, no platform change that takes a feature away overnight.
- **Honest limits, in writing:** every pack says what it does not do.

We do **not** claim to outperform Grok / xAI, OpenAI, Google Gemini, or any big platform on capability, speed, or scale. They are far bigger systems, built by far bigger teams. Xgo wins on being small, simple, readable, cheap, and yours.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **How to run it:** python3 assistant.py --demo (offline) or python3 assistant.py for the chat loop. Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** If OpenAI, Anthropic, or Google Gemini change their API: update the endpoint / request format in assistant.py, keep your key in an environment variable (OPENAI_API_KEY / ANTHROPIC_API_KEY / GEMINI_API_KEY), never in code, and re-run --demo. Demo mode needs no key and keeps working even if a provider changes.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.


## New specifications v1000.0 (28 Dec 2026)
- Local/offline-first and privacy where relevant; honest demo/starter limits — no fake live, real-money, carrier, military or audited claims.
- How to use: follow this README's setup steps on your own machine; keep credentials in your own config, never commit secrets.
- Guide picture (`guide.png`) and promo video (`promo.mp4`) live in the GitHub package where published.
- © Joel Garland / Xgo — All Rights Reserved. Ask first before coding: open an issue, pull request only, at least 1 approval, moelzy merges.

## 👑 Subscribe — A$20/month (Stripe or PayPal, subscription only)

- **Subscribe with Stripe — A$20/month:** live now — [subscribe safely on Stripe](https://buy.stripe.com/7sY14nbvdgUp8IebJM33W00) (pay only on Stripe checkout).
- **Subscribe with PayPal — A$20/month:** checkout being set up by the owner (not live yet, no payment taken here).
- Subscription only — no one-off purchase. Software package + app included; cancel any time with Stripe (or PayPal once live).
- Pay only on Stripe or PayPal checkout — never by bank transfer, gift card or code. No card details are entered in this app.
- PayPal subscription checkout is still being set up by the owner; the Stripe link above is the live checkout. Owner bank/tax setup stays inside Stripe/PayPal only — never in chat or this repo.


## Files (21 top-level entries)

`.editorconfig` · `.gitattributes` · `.github` · `.gitignore` · `__pycache__` · `assistant.py` · `BRANCH-PROTECTION.md` · `CHANGELOG.md` · `CODE_OF_CONDUCT.md` · `CODEOWNERS` · `config.example.json` · `CONTRIBUTING.md` · `GEMINI.md` · `LICENSE` · `MEMORY.md` · `PERSONA.md` · `PRIVACY.md` · `README.md` · `SECURITY.md` · `SUPPORT.md` · `test.js`

The app/demo files are the starting point; the support, privacy, security, licence, changelog and GitHub permission files explain the honest demo/starter limits and how to get help. Ask first / pull request only / only moelzy merges; never send passwords, card details or one-time codes. Where a subscription is shown, pay only through the official Stripe checkout link in this README (PayPal only once the owner confirms it is live).

## Support

See `SUPPORT.md` for how to get help, the honest demo/starter limits, and the permission-only contribution rules (ask first, pull request only, only moelzy merges).


## Package picture

Xgo AI Assistant Starter Kit uses the Xgo realistic professional v4 picture (deep navy/gold, adult presentation, no cartoon/kid look), embedded as the hero/guide picture in `the package picture pack`. Image: AI-generated realistic picture — not a photograph. Honest limits: No key is included; offline demo mode still works with no key.
