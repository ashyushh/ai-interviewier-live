# AI Interviewer

AI Interviewer is a resume-aware mock-interview web application built with FastAPI, SQLite,
Groq, and optional Beyond Presence integration.

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```sh
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and optionally set `GROQ_API_KEY`.
4. Run:

   ```sh
   uvicorn app.main:app --reload
   ```

5. Open `http://127.0.0.1:8000`.

Text interview mode works without Groq using the fallback question bank and neutral evaluation.
Configure Groq for resume parsing, plan generation, and answer evaluation. Beyond Presence,
STT, and TTS credentials are isolated behind provider configuration; text mode remains the
complete fallback.

## API

API routes are under `/api/v1/sessions` and `/api/v1/video/status`. Session IDs are opaque and
resume files are stored outside public serving directories.

## Tests

```sh
pytest
```

## Privacy

Resume and answer data is used for the interview. Configure retention and deletion according to
local policy. AI scores are practice guidance and not hiring predictions.
