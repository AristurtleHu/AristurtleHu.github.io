---
title: 'SMS Sync Across Two Phones with SMS Forwarder and ntfy'
date: 2026-12-12
permalink: /posts/SMS-Sync-with-SMS-Forwarder-and-ntfy/
categories: [Blog]
tags:
  - Android
  - SMS
  - ntfy
  - Automation
---

Forwarding incoming SMS from two Android phones into one shared ntfy topic so both phones see every message — and how to do it without turning ntfy into an open relay.

Android does not let a third-party app write into the system SMS database unless it is the default SMS app, and carriers do not sync SMS between phones. True two-phone SMS inbox sync is therefore not something a normal app can do. The practical workaround is notification mirroring: both phones forward every incoming SMS to a shared push channel, and both phones subscribe to that channel. The original SMS stays on the phone that received it, while the content shows up on both.

The stack here is [SMS Forwarder](https://github.com/pppscn/SmsForwarder) (the open-source Android app) plus [ntfy](https://ntfy.sh/) for delivery.

## How the Pieces Fit

```
Phone A incoming SMS ─┐                                        
                      ├─ SMS Forwarder ── HTTPS ──► ntfy topic ──► ntfy app on Phone A & B
Phone B incoming SMS ─┘                                        
```

- **SMS Forwarder** runs on each phone, listens for incoming SMS, applies rules, and calls a webhook.
- **ntfy** is a simple HTTP publish/subscribe notification server. You publish by POSTing plain text to `https://<server>/<topic>`, or by POSTing a JSON object containing `topic` and `message` to the server root `https://<server>/`. Any client subscribed to that topic receives it as a push notification.
- Forwarding the SMS does not trigger SMS Forwarder again (it listens to SMS broadcasts, not ntfy notifications), so there is no loop.

## Setup

### 1. Pick an ntfy topic (or self-host)

The simplest option is the public `ntfy.sh` server with a long random topic:

```bash
openssl rand -hex 16      # e.g. 9f2c...  -> topic name
```

Use something like `https://ntfy.sh/<32-random-hex-chars>`. Treat the topic name as a password: on the public server, anyone who knows the topic can read and publish to it.

Install the ntfy Android app on both phones and subscribe to that topic.

### 2. Configure SMS Forwarder on both phones

Install SMS Forwarder on both phones and grant SMS receive permission. Create a rule that matches incoming messages (all senders, or a filtered list/sender keywords) and add a **Webhook** sending channel.

SMS Forwarder's Webhook sender has a URL, method, headers, and a **message template / params** field. The template is JSON-aware: if it starts with `{`, SMS Forwarder sends it as a JSON body (this is the usual way to talk to ntfy). Publish to ntfy's root URL and put the topic inside the JSON:

- Method: `POST`
- Webhook Server: `https://ntfy.sh/` (the root URL — ntfy requires the topic in the JSON body when publishing this way)
- Message template (JSON):

```json
{
  "topic": "<your-topic>",
  "message": "[msg]",
  "priority": 3,
  "tags": ["incoming_envelope"]
}
```

SMS Forwarder replaces placeholders inside the template: `[msg]` is the SMS body, `[from]` is the sender, `[device_mark]` is the device name, and `[receive_time]` is the timestamp. If you want a multi-line message, use `\n` inside the JSON string (a raw line break makes the JSON invalid). Add an `Authorization: Bearer tk_...` header row if you use a self-hosted ntfy with authentication.

The JSON fields are ntfy message parameters:

| Field      | Meaning                                                                                                                                                                                                                                                      |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `topic`    | Required; the topic to publish to (must match what the phones subscribe to)                                                                                                                                                                                  |
| `message`  | Notification body; `[msg]` is replaced by the SMS content. Use `"[from]: [msg]"` if you also want the sender                                                                                                                                                 |
| `priority` | `1` min, `2` low, `3` default, `4` high, `5` max/urgent. `3` is a normal notification; `4`/`5` make the alert more prominent (5 asks Android for urgent behaviour, subject to system notification settings)                                                  |
| `tags`     | Optional list of tag strings. ntfy turns recognised emoji shortcodes into an emoji (e.g. `incoming_envelope`, `warning`, `phone`, `skull`); any other string is shown as a plain tag chip. `incoming_envelope` is the envelope emoji — note the trailing `e` |
| `title`    | Optional notification title; if omitted ntfy uses the topic short URL (e.g. `ntfy.sh/<topic>`)                                                                                                                                                               |

A useful variant if you want to tell which phone received the SMS (add `title`, and include `[from]`):

```json
{
  "topic": "<your-topic>",
  "title": "SMS from Phone A",
  "message": "[from]: [msg]",
  "priority": 3,
  "tags": ["incoming_envelope"]
}
```

Enable the rule on both phones (use a different `title` on phone B so you can tell which phone received the message), and install/subscribe both phones to the same topic in the ntfy app.

If you prefer ntfy's plain-text publishing instead of JSON, post to `https://ntfy.sh/<your-topic>` with a `Content-Type: text/plain` header and a body template such as:

```
[from]
[msg]
```

In SMS Forwarder, plain text only takes the text branch when a `text/*` Content-Type header is configured; otherwise the template is treated as form params. That is why JSON + root URL is the less surprising setup.

Reliability notes on Android:

- Allow SMS Forwarder to run in the background / disable battery optimization and enable autostart.
- Keep its persistent notification enabled.
- Test by sending an SMS from another number to each phone separately and confirm both ntfy apps receive it.

### 3. Keep the topic healthy

- Use a different `title` JSON field or `message` prefix per phone so you can tell which phone received the message.
- If both phones double-notify for the same SMS, check that each phone only has one forwarding rule active and that the same SIM is not broadcasting twice through a second app.
- ntfy keeps a limited message history by default depending on server settings; if you need long-term storage, forward to your own endpoint or use a self-hosted server with `cache-duration` configured.

## Security: Do Not Make ntfy Easy to Break

SMS messages routinely contain one-time codes, bank notices, delivery details, and personal conversations. Forwarding them through a public push server is a real privacy exposure. The key points:

### If you use ntfy.sh (public server)

- **Use a long random topic** (≥ 32 random chars). Short names like `myphone` or your phone number are trivially guessable and can be read or spammed by anyone.
- **There is no end-to-end encryption**: the ntfy server sees the plaintext message, and the topic is the only access control. Anyone who guesses/learns the topic sees new messages.
- **Do not forward everything blindly**: filter out OTP/bank/security messages in SMS Forwarder by sender or keyword, and avoid forwarding verification codes to a third-party notification service.
- **Turn off lock-screen notification previews** for ntfy (or set ntfy to hide content), so SMS content is not visible on the lock screen.
- **Use HTTPS only** — never plain HTTP; the default `https://ntfy.sh` is TLS, keep it that way.

### If you self-host ntfy

Self-hosting gives you control but adds attack surface. Keep it minimal:

- Run the official `binwiederhier/ntfy` Docker image and put it behind a reverse proxy (Caddy or Nginx) with automatic HTTPS on port 443. Do not expose the raw ntfy port to the internet.
- **Require authentication** in `server.yml`:
  - `auth-file` with generated users/tokens
  - `auth-default-access: deny-all`
  - `enable-signup: false`
- Give each client scoped permissions: SMS Forwarder gets a **write-only** token for the topic; each phone's subscriber gets **read-only** access. Issue separate tokens per device so one can be revoked independently.
- Set `behind-proxy: true`, `base-url`, and bind the container to localhost only (`127.0.0.1`), with only the reverse proxy exposed.
- Keep the image updated, restrict firewall rules to 80/443, and don't expose the admin API or web UI without auth.
- Simpler and safer: if you don't want a public endpoint at all, run ntfy on a private network such as Tailscale/WireGuard and point both phones and the forwarder at its private address. No public ports, no certificate/reverse-proxy maintenance.

The rule of thumb: the more knobs and public endpoints you open, the more likely the notification toy becomes an entry point. For two phones, a random topic with filtered messages (public ntfy.sh) or a private tailnet-only ntfy is usually the right trade-off.

## Limitations

- This is **notification mirroring**, not OS-level SMS inbox sync: the forwarded message does not appear in the other phone's SMS conversation list, and replying from the other phone sends SMS from that phone's SIM/number.
- MMS/RCS messages and rich content are not covered by plain SMS forwarding.
- If a phone is offline or the forwarder is killed, that message is missed; background permissions matter more than server setup.
