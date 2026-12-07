# Query Distribution System

From the repository root, copy the template and fill in the settings in `.env` for the services you run.

```sh
cp .env.example .env
```

| Setting | Used by |
| --- | --- |
| `GEMINI_API_KEY` | Feedback, internal queries, weekly summaries, and the function-calling example. |
| `GEMINI_SCHEDULER_API_KEY` | Scheduling scripts and the scheduler used by the query server. |
| `LARK_APP_ID` and `LARK_APP_SECRET` | Feishu/Lark app credentials from the developer console. |
| `LARK_SPREADSHEET_TOKEN` | Identifier of the spreadsheet the app reads and updates. |

Load the settings into your shell before running the launcher or an individual script. The launcher uses the Python virtual environment at `agent/`.

```sh
set -a
. ./.env
set +a
./run_agents.sh
```

Open the [calendar](http://127.0.0.1:5500/calendar/index.html) in your browser.

For `create_doc.py`, put the Google OAuth client file at `credentials.json` in your working directory. The script saves its OAuth session in `token.json` there.
