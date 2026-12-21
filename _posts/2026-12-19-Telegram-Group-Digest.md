---
title: 'Daily Telegram Group Digest on GitHub Actions'
date: 2026-12-19
permalink: /posts/Telegram-Group-Digest/
categories: [Blog]
github: https://github.com/AristurtleHu/TelegramBot-Public
tags:
  - Telegram
  - Telethon
  - GitHub Actions
  - LLM
  - Automation
---

A small bot that summarizes your Telegram groups once a day and delivers the digest to Saved Messages. It runs on GitHub Actions, so no server or always-on computer is needed.

Code and full documentation: **[AristurtleHu/TelegramBot-Public](https://github.com/AristurtleHu/TelegramBot-Public)**. Below is the short version of how to set it up.

## What It Does

- Reads the last 24 hours of messages from the groups you configure (using your own Telegram account, so no bot has to be added to the group)
- Sends the transcript to an OpenAI-compatible LLM and asks for a compact three-section summary
- Posts the summary to your Telegram Saved Messages every morning at 09:00 UTC+8 via GitHub Actions

## Setup

You need [uv](https://docs.astral.sh/uv/), a Telegram account that is already a member of the groups, and an LLM API key (OpenAI, DeepSeek, Gemini's OpenAI-compatible endpoint, or any OpenAI-compatible provider).

1. **Clone the repo**

   ```bash
   git clone https://github.com/AristurtleHu/TelegramBot-Public.git
   cd TelegramBot-Public
   ```

2. **Fill in `config.json`**

   - `api_id` / `api_hash`: from <https://my.telegram.org> → API development tools
   - `model` / `base_url`: your LLM provider and its OpenAI-compatible base URL. The default config uses DeepSeek's `deepseek-flash` with `https://api.deepseek.com`; change both if you use another provider.
   - `max_tokens` / `reasoning_effort`: defaults are `32768` and `"low"` for DeepSeek; lower `max_tokens` and leave `reasoning_effort` empty if your provider/model does not support them.

3. **Generate the Telegram session and find your groups**

   ```bash
   uv run login.py           # prints the TG_SESSION string after phone/code/2FA
   uv run main.py --list     # prints group names and IDs
   ```

   `login.py` prints the session string without saving a local session file; either `export TG_SESSION="<the printed string>"` before running `main.py`, or let `main.py` ask you to log in again (it saves a local `telegram.session`, which is gitignored).

   Put the target group IDs into `config.json` under `chats`.

4. **Test locally**

   ```bash
   export LLM_API_KEY="your-key"    # PowerShell: $env:LLM_API_KEY = "your-key"
   uv run main.py --dry             # print the digest without sending
   ```

5. **Put it on GitHub Actions**

   Keep your configured copy in a **private** repository (not a public fork) and push it there, then add four repository secrets under **Settings → Secrets and variables → Actions**:

   | Secret | Value |
   | --- | --- |
   | `TG_API_ID` | your `api_id` |
   | `TG_API_HASH` | your `api_hash` |
   | `TG_SESSION` | the string printed by `uv run login.py` |
   | `LLM_API_KEY` | your LLM API key |

   Open **Actions → daily-digest → Run workflow** once to verify; after that it runs daily at `0 1 * * *` UTC (09:00 Beijing time).

## Notes

- **Keep the repo private.** `config.json` contains your group IDs, and `TG_SESSION` grants full access to your Telegram account — never commit it; store it only as a GitHub secret.
- **LLM privacy**: group messages are sent to your chosen LLM provider. Check its data-use policy and only summarize groups you are comfortable processing that way.
- **Output language/style**: the prompt lives in `main.py` (`PROMPT`); edit it if you want a different language or format.
- **GitHub Actions**: cron times are UTC and runs can be delayed a few minutes; scheduled workflows pause after 60 days without repository activity, so trigger a run or push a commit to re-enable.

Full configuration reference, implementation notes, and troubleshooting are in the [README](https://github.com/AristurtleHu/TelegramBot-Public#readme).
