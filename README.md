# Agent Exploration — Digital Twin

An AI **Digital Twin** chatbot representing **Kimberly Lopez**. It answers questions grounded strictly in a LinkedIn PDF profile and summary, records follow-up emails and unanswered questions via Gmail SMTP, and presents a Hobonichi-inspired developer journal UI built with Gradio 6.

**Live demo:** [https://kimlopezktl-twin.fly.dev/](https://kimlopezktl-twin.fly.dev/)

## Tech Stack

- **LLM:** Google Gemini Interactions API (`gemini-3.5-flash-lite` via `google-genai`)
- **UI:** Gradio 6 (`gr.Blocks` + `gr.ChatInterface` with custom light-mode journal theme)
- **Notifications:** Gmail SMTP (`smtplib.SMTP_SSL` on port `465`)
- **Document Parsing:** `pypdf`
- **Packaging:** Python 3.12 + `uv`
- **Hosting:** Fly.io (`sin` region, Docker)

## Project Structure

```text
agent-exploration/
├── digital_twin/
│   ├── app.py              # Gradio app entry point & streaming Gemini tool-calling loop
│   ├── context.py          # Loads twin/Profile.pdf & twin/summary.txt, system prompt & examples
│   ├── tools.py            # Gmail SMTP notifications & tool declarations/handler
│   ├── styles.py           # Hobonichi-inspired Gradio 6 theme, CSS, and Google Fonts HEAD
│   ├── digital_twin.ipynb  # Exploratory notebook
│   └── twin/
│       ├── Profile.pdf     # LinkedIn profile export
│       └── summary.txt     # Short bio summary
├── data_science/
│   └── gemini/types.py     # Local `GeminiModelType` StrEnum package
├── notebooks/              # Experiment notebooks
├── references/             # Reference labs & cheatlists (`fly_cheatlist.md`, `uv_cheatlist.md`, `gemini_references.md`)
├── Dockerfile              # Container image definition (builds from repo root)
├── .dockerignore           # Excludes secrets, venvs, notebooks, and local logs
├── fly.toml                # Fly.io configuration (`kimlopezktl-twin`)
├── pyproject.toml          # Project metadata & dependencies (includes `data_science` package)
└── uv.lock                 # Locked dependency graph
```

## Prerequisites

- Python `>=3.11` (project uses `3.12`)
- [`uv`](https://docs.astral.sh/uv/)
- A **Gemini API key**
- A **Gmail address** and **16-character Google App Password** (for notification tools)

## Local Setup

1. **Install dependencies** from `agent-exploration/`:
   ```bash
   uv sync
   ```

2. **Create a `.env` file** in `agent-exploration/`:
   ```env
   GEMINI_API_KEY="your-gemini-api-key"
   GMAIL_ADDRESS="you@gmail.com"
   GMAIL_APP_PASSWORD="your-16-char-app-password"
   GMAIL_RECIPIENT="you@gmail.com"
   ```
   | Variable | Required | Purpose |
   |---|---|---|
   | `GEMINI_API_KEY` | Yes | Read automatically by `genai.Client()` |
   | `GMAIL_ADDRESS` | Yes (for email tools) | Gmail sender address for SMTP login |
   | `GMAIL_APP_PASSWORD` | Yes (for email tools) | Google App Password for SMTP auth |
   | `GMAIL_RECIPIENT` | Optional | Recipient for notifications (defaults to `GMAIL_ADDRESS`) |

3. **Run the app:**
   ```bash
   uv run python digital_twin/app.py
   ```
   Open [http://localhost:7860](http://localhost:7860) in your browser.

   Optional environment overrides:
   - `GRADIO_SERVER_NAME` (default: `0.0.0.0`)
   - `PORT` / `GRADIO_SERVER_PORT` (default: `7860`)

## How It Works

- **Strict Grounding:** [context.py](digital_twin/context.py) loads `twin/Profile.pdf` and `twin/summary.txt` relative to `context.py` and embeds them into `TWIN_SYSTEM_PROMPT`.
- **Per-Session State:** [app.py](digital_twin/app.py) stores each visitor's Gemini `interaction_id` inside a per-session `gr.State(None)` so concurrent users do not overwrite each other's conversations.
- **Function Calling Tools:** [tools.py](digital_twin/tools.py) exposes two tools to Gemini:
  - `record_user_details(email, name, notes)` — emails follow-up contact details.
  - `record_unknown_question(question)` — emails questions the twin couldn't answer from its knowledge base.
- **Error Handling:** Tool calls are dispatched via `TOOL_FUNCTIONS` and wrapped in `try/except`, returning clean error messages to the model and logging failures instead of crashing the chat turn.

## Deploying to Fly.io

Deployment is configured in [fly.toml](fly.toml) (`app = "kimlopezktl-twin"`, `primary_region = "sin"`, `internal_port = 7860`, `memory = "1gb"`) and [Dockerfile](Dockerfile).

See [references/fly_cheatlist.md](references/fly_cheatlist.md) for the quick command list:

1. **Install `flyctl` and sign in** (from any directory):
   ```bash
   brew install flyctl
   fly auth login
   ```
2. **Initialize (first time only)** from `agent-exploration/`:
   ```bash
   fly launch --no-deploy
   ```
3. **Set encrypted secrets** in the Fly.io dashboard UI (**best practice** so secrets never end up in your shell history). Open your app in `https://fly.io/dashboard` → **Secrets** and add:
   - `GEMINI_API_KEY` *(required)*
   - `GMAIL_ADDRESS` *(required for email tools)*
   - `GMAIL_APP_PASSWORD` *(required for email tools)*
   - `GMAIL_RECIPIENT` *(optional — defaults to `GMAIL_ADDRESS`)*
4. **Deploy and verify:**
   ```bash
   fly deploy
   fly status
   fly open
   fly logs
   ```

> **Note on Gmail SMTP on Fly.io:** Outbound SMTP on port `465` from shared cloud IPs can occasionally be throttled or blocked by mail providers. Test an email tool call after deploying; if it times out or disconnects, switch [tools.py](digital_twin/tools.py) to port `587` (`STARTTLS`) or an HTTPS email API (such as Resend or Postmark).

## Privacy & Security Notes

- Never commit `.env` or secret values (already excluded by `.gitignore` and `.dockerignore`).
- `digital_twin/emails.txt` contains local test emails and is excluded from Docker builds.
- Check notebook outputs in `digital_twin/digital_twin.ipynb` before pushing to a public repository, as they may contain personal contact info extracted from `Profile.pdf`.
