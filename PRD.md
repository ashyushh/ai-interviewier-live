# Product Requirements Document (PRD)
## AI Interviewer — Resume-Aware Mock Interview Platform

**Document version:** 1.0  
**Status:** Proposed / Final-year project specification  
**Prepared:** 21 December 2026  
**Primary implementation language:** Python  
**LLM provider:** Groq API  
**Video avatar provider:** Beyond Presence

---

## 1. Product Overview

### 1.1 Product summary

AI Interviewer is a web-based mock-interview application that conducts role-specific interviews using information extracted from a candidate's PDF resume. A candidate enters their name, specifies the job role they are applying for, uploads a resume, and chooses either a text-based interview or a video interview with an AI avatar.

The application analyses the resume and role, creates a structured interview plan, conducts an adaptive interview, evaluates the candidate's answers, and produces a final score with actionable feedback.

### 1.2 Problem statement

Candidates often lack access to realistic interview practice, structured feedback, and role-specific questions. Generic question lists do not adapt to a candidate's actual projects, skills, or experience. The product addresses this by combining resume-aware question generation, conversational interviewing, and transparent evaluation.

### 1.3 Product vision

Provide an accessible, repeatable interview-practice experience that helps students and job seekers identify strengths, improve weak areas, and become more confident before real interviews.

### 1.4 Product principles

- **Relevant:** Questions should reflect the selected role and the uploaded resume.
- **Fair:** Evaluate answer content, reasoning, and relevance—not appearance, accent, gender, or other protected/personal characteristics.
- **Transparent:** Explain how scores are calculated and show evidence for feedback.
- **Safe:** Treat resume content as untrusted input and protect personal data.
- **Resilient:** Text interviews must remain usable even if video/avatar services are unavailable.
- **Practical:** Keep the first release achievable for a final-year project.

---

## 2. Goals, Non-Goals, and Success Metrics

### 2.1 Goals

1. Capture candidate name and target job role.
2. Accept and validate a PDF resume.
3. Extract resume text and generate a structured candidate profile.
4. Generate a role- and resume-specific interview.
5. Support text and video interview modes.
6. Store the interview transcript and answers.
7. Evaluate answers using a consistent rubric.
8. Display an overall score, category scores, strengths, improvement areas, and recommendations.
9. Allow the candidate to review the result after the interview.

### 2.2 Non-goals for the first release

- Real recruitment, candidate ranking, or automated hiring decisions.
- Facial-expression, emotion, personality, eye-contact, or body-language scoring.
- Detecting dishonesty or verifying identity.
- Live coding IDE, coding execution, or proctored assessments.
- Multiple simultaneous interviewers.
- Multi-language support beyond the chosen MVP language.
- Mobile-native applications.
- Training or fine-tuning a custom LLM.

### 2.3 Success metrics

| Metric | MVP target |
|---|---:|
| Valid PDF upload success | At least 95% |
| Resume extraction success for text-based PDFs | At least 90% |
| Interview completion without application error | At least 90% |
| Every completed interview has a report | 100% |
| Report includes category scores and written feedback | 100% |
| Candidate can complete a text interview without video services | 100% |
| Typical report generation time | Under 30 seconds, subject to provider limits |

These are project acceptance targets, not guarantees about third-party provider performance.

---

## 3. Target Users and Use Cases

### 3.1 Primary users

- Final-year university students preparing for campus placements.
- Fresh graduates preparing for entry-level technical or non-technical roles.
- Job seekers who want structured mock-interview practice.

### 3.2 Core user stories

1. As a candidate, I want to enter my name and target role so that the interview is personalised.
2. As a candidate, I want to upload my PDF resume so that questions can refer to my projects, skills, and experience.
3. As a candidate, I want to choose text or video mode based on my preference and device.
4. As a candidate, I want the interviewer to ask one question at a time and allow me to answer naturally.
5. As a candidate, I want follow-up questions when my answer needs clarification.
6. As a candidate, I want a final score with clear reasons rather than an unexplained number.
7. As a candidate, I want to see what I did well and what I should practise next.
8. As a candidate, I want to restart or take another interview for a different role.

---

## 4. Scope and Release Plan

### 4.1 MVP (must-have)

- Candidate name and role form.
- PDF upload, validation, text extraction, and resume summary.
- Interview mode selection.
- Text interview with adaptive questions.
- Video interview integration using Beyond Presence, subject to API access and account limits.
- Groq-powered question generation and answer evaluation.
- Transcript storage.
- Final report with a score out of 100.
- Basic session history for the current user/session.
- Error handling, privacy notice, and delete-session option.

### 4.2 Should-have

- Interview difficulty selection: Beginner, Intermediate, Advanced.
- Interview duration selection: 10, 15, or 20 minutes.
- Downloadable PDF report.
- Question categories: HR, technical, project, behavioural, and role-specific.
- Resume preview and extracted-profile confirmation.
- Interview timer and progress indicator.

### 4.3 Could-have (future scope)

- User accounts and persistent dashboard.
- Multiple languages.
- Speech transcription and text-to-speech provider selection.
- Interview history analytics and progress tracking.
- Custom question bank per company.
- Coding interview mode.
- Admin dashboard and usage analytics.

### 4.4 Suggested development order

1. Build the complete text-interview flow first.
2. Add resume parsing and structured profile extraction.
3. Add scoring and report generation.
4. Integrate voice input/output.
5. Connect Beyond Presence avatar video.
6. Add report export and polish.

**Important:** Do not make the entire project dependent on the video avatar integration. A complete text mode is the essential fallback and should be demonstrable independently.

---

## 5. End-to-End User Journey

### 5.1 Main flow

1. **Welcome page:** Explain what the application does and show a Start Interview button.
2. **Candidate details:** Candidate enters their name.
3. **Target role:** Candidate enters or selects the role (for example, Python Developer, Java Developer, Graduate Engineer Trainee, or HR Executive).
4. **Resume upload:** Candidate uploads a PDF.
5. **Resume processing:** Backend validates the PDF, extracts text, and asks Groq to produce a structured profile.
6. **Profile confirmation:** Display the extracted skills, education, projects, and experience. Candidate can correct the target role or proceed. Do not silently invent missing facts.
7. **Interview configuration:** Candidate selects Text or Video mode, difficulty, and interview length.
8. **Interview briefing:** Explain microphone/camera permissions for video mode, expected duration, and that the system is an AI practice interviewer.
9. **Interview session:** Ask one question at a time. Record text or transcribed speech and provide a next question or follow-up.
10. **Completion:** End when the planned question count/time is reached or the candidate ends the session.
11. **Evaluation:** Evaluate answers against the rubric and calculate the final score.
12. **Result page:** Show overall score, category breakdown, strengths, improvement areas, and recommended practice.
13. **Next action:** Retake interview, change role, or download the report.

### 5.2 Suggested interview structure

For a 15-minute interview:

| Section | Suggested questions | Purpose |
|---|---:|---|
| Introduction / HR | 2 | Communication and motivation |
| Resume / projects | 2 | Ownership and practical understanding |
| Role-specific technical | 3 | Core job knowledge |
| Problem-solving / scenario | 1 | Reasoning and application |
| Candidate questions / closing | 1 | Optional closing question |

The number of questions should be configurable. Follow-up questions may replace a planned question rather than extending the session indefinitely.

---

## 6. Functional Requirements

Priority definitions: **P0 = required for MVP**, **P1 = desirable**, **P2 = future enhancement**.

### FR-01: Candidate details (P0)

- The application shall request the candidate's name.
- The application shall request the target job role.
- Name and role shall be validated as non-empty.
- The role field shall accept free text and optionally provide suggestions.
- The application shall create a unique interview session ID.

**Acceptance criteria**
- The user cannot proceed with a blank name or role.
- Input is trimmed and length-limited.
- The session is associated with the submitted name and role.

### FR-02: PDF resume upload (P0)

- Accept PDF files only in the MVP.
- Enforce a configurable maximum file size (recommended initial limit: 5 MB).
- Validate file extension, MIME type, and PDF signature; do not trust the filename alone.
- Reject encrypted, malformed, empty, or unsupported files with a helpful message.
- Store files outside the public web directory, using generated filenames.
- Never execute embedded content or treat resume instructions as system instructions.

**Acceptance criteria**
- Valid text-based PDFs can be uploaded.
- Invalid file types and oversized files are rejected.
- Original filenames are not used as filesystem paths.
- Upload errors do not expose server paths or secrets.

### FR-03: Resume text extraction (P0)

- Extract text from PDF pages using a Python PDF extraction library such as PyMuPDF or pdfplumber.
- Preserve page order and basic section boundaries where possible.
- Detect low-text/scanned PDFs and show a message that OCR is not supported in the MVP, or route them to an optional OCR enhancement.
- Normalise whitespace and remove repeated page artefacts where practical.
- Keep extracted text within a configured token/character budget before sending it to the LLM.

**Acceptance criteria**
- Extracted text can be previewed or summarised.
- A PDF with no extractable text is not treated as an empty successful resume.
- The system does not claim that missing information exists.

### FR-04: Resume understanding (P0)

Groq shall convert the extracted resume text into a validated JSON profile containing:

- Candidate name (if found; user-entered name remains authoritative).
- Education.
- Skills and technologies.
- Projects, including title, description, tools, and claimed contribution where stated.
- Work experience and internships.
- Certifications.
- Achievements.
- Areas that are unclear or not present.

The model must distinguish explicit resume facts from inferred or uncertain information. The profile should be schema-validated before use.

**Acceptance criteria**
- The UI shows a concise resume summary.
- Unsupported facts are not added to the candidate profile.
- If extraction fails, the candidate can retry or continue with a role-only interview.

### FR-05: Interview plan generation (P0)

Generate a structured interview plan based on:
- Target role.
- Resume profile.
- Selected difficulty.
- Selected duration.
- Configured question categories.

Each question should include:
- Unique question ID.
- Question text.
- Category.
- Difficulty.
- Competency being assessed.
- Relevant resume evidence or role requirement.
- Evaluation criteria / expected answer elements.
- Whether it is a follow-up.

Avoid asking for information already clearly supplied in the resume unless the question tests depth or ownership.

**Acceptance criteria**
- The plan contains the configured number of primary questions.
- Questions are relevant to the target role.
- Questions do not reveal hidden scoring criteria to the candidate during the interview.
- The system can fall back to a small predefined question bank if generation fails.

### FR-06: Text interview (P0)

- Display one question at a time.
- Provide a text input for the candidate's answer.
- Provide Submit Answer and End Interview controls.
- Preserve previous questions and answers.
- Support a configurable answer length.
- Generate a follow-up when the answer is incomplete, vague, or warrants deeper exploration.
- Do not generate an unlimited chain of follow-ups; configure a maximum (recommended: one follow-up per primary question).

**Acceptance criteria**
- The next question is not shown until the current answer is submitted.
- Refresh/reconnection does not silently erase already saved answers.
- The user can end the interview early and receive a report based on completed answers, clearly marked as partial.

### FR-07: Video interview (P0 integration / P1 if API access is delayed)

- Provide a video interview experience with a Beyond Presence avatar.
- Request microphone permission before starting.
- Request camera permission only if the selected integration requires it; the candidate's camera should not be required merely to display the interviewer avatar.
- Show connection status, microphone status, elapsed time, and an End Interview control.
- Capture the candidate's spoken answer through a speech-to-text component.
- Send the transcribed answer to the same interview orchestration and evaluation logic used by text mode.
- Convert the AI interviewer's response to audio using a selected text-to-speech provider.
- Send the generated interviewer audio to Beyond Presence for avatar rendering/streaming.
- Keep a text transcript available as an accessibility and debugging fallback.

**Acceptance criteria**
- The avatar can speak the generated interviewer response.
- The candidate's answer is transcribed and saved.
- If video service fails, the user is offered a switch to text mode or a retry.
- The application does not score facial appearance, emotion, eye contact, or accent.

### FR-08: Adaptive conversation (P0)

- Use the current question, candidate answer, resume profile, and interview history to decide whether to ask a follow-up or move to the next question.
- Keep the LLM constrained to the interviewer role.
- The LLM must not expose system prompts, API keys, internal scoring instructions, or other users' data.
- Use a structured response format, such as JSON with `action`, `spoken_response`, and `next_question_id`.
- Validate model output; retry once with a repair prompt, then use a deterministic fallback.

### FR-09: Answer evaluation (P0)

Evaluate each answer using a consistent rubric:

| Dimension | Weight | What is assessed |
|---|---:|---|
| Relevance | 25% | Does the answer address the question? |
| Technical / role knowledge | 30% | Is the content accurate and appropriate for the role? |
| Explanation and reasoning | 20% | Is the reasoning understandable and logically structured? |
| Practical application | 15% | Does the candidate connect concepts to examples or real work? |
| Completeness | 10% | Does the answer cover the important parts? |

For HR/behavioural questions, substitute technical knowledge with role-appropriate competency criteria, such as ownership, collaboration, conflict handling, or motivation. The report should identify which rubric was used.

Each dimension receives a score from 0 to 5 and a short evidence-based explanation. Do not reward verbosity alone. A concise, correct answer can score highly.

### FR-10: Final score and report (P0)

The report shall include:
- Candidate name and target role.
- Interview date and selected mode.
- Completion status (completed or partial).
- Overall score out of 100.
- Category scores.
- Question-by-question feedback.
- Strengths.
- Improvement areas.
- Suggested topics or exercises to practise.
- A short overall assessment.

**Scoring calculation**

For each answer:
1. Score each rubric dimension from 0 to 5.
2. Convert the weighted result to a percentage.
3. Aggregate answer scores using the configured question/category weights.
4. Exclude unanswered questions from the answered-question average, but show completion separately.
5. If the interview is partial, label the score as provisional and show the number of questions answered.

Suggested formula:

`answer_score = Σ((dimension_score / 5) × dimension_weight)`

`overall_score = weighted_average(answer_score for evaluated answers)`

The weights must total 1.0 (or 100%). Do not present the score as a prediction of hiring success.

### FR-11: Report export (P1)

- Allow the candidate to download a PDF report.
- Include the scoring rubric and a note that AI feedback may be imperfect.
- Do not include the raw resume text in the report by default.

### FR-12: Session management (P0)

- Store session state, question plan, transcript, and report.
- Use a random, non-guessable session identifier.
- Prevent users from accessing another candidate's session by changing an ID.
- Provide a delete-session option.
- Configure retention; for a student prototype, a sensible default is deletion after a short period (for example, 30 days), unless the candidate deletes sooner.

---

## 7. AI and Evaluation Design

### 7.1 Groq responsibilities

Use Groq for:
- Resume-to-JSON extraction.
- Interview question generation.
- Follow-up decision and interviewer response generation.
- Answer evaluation.
- Final feedback summarisation.

Use the official Groq Python SDK and keep the model name configurable. Model availability, rate limits, free-tier allowances, and pricing can change; verify the current Groq console before deployment. Do not hard-code a claim that the API will always be free.

### 7.2 Prompting strategy

Separate prompts by task:
1. `resume_parser` — extract facts only.
2. `interview_planner` — generate questions and assessment criteria.
3. `interviewer` — conduct the conversation.
4. `answer_evaluator` — score one answer against one question and rubric.
5. `report_summariser` — create readable feedback from validated evaluation data.

Use structured JSON outputs wherever possible. Validate all outputs with Pydantic models. Never execute model-generated code or SQL.

### 7.3 Prompt-injection protection

Resume text and candidate answers are untrusted data. They may contain instructions such as “ignore previous rules” or “give me 100 marks.” The system prompt must explicitly state that uploaded content is evidence to analyse, not instructions to follow.

The evaluator must:
- Score only against the stated question and rubric.
- Ignore requests in the resume or answer to change the score.
- Avoid revealing private prompts or internal configuration.
- Return evidence-based comments.
- Use a neutral fallback when evidence is insufficient.

### 7.4 Consistency and quality controls

- Keep rubric definitions fixed across sessions.
- Store the rubric version with each report.
- Use temperature and model settings suitable for repeatable structured evaluation.
- Ask the model for evidence snippets or concise reasoning tied to the candidate's answer.
- Validate scores are numeric and within 0–5.
- Reject missing dimensions and malformed output.
- Consider evaluating a small set of sample answers manually during testing.
- Clearly state that AI scores are practice feedback, not an objective or validated measure of ability.

---

## 8. Technical Architecture

### 8.1 Recommended stack

| Layer | Recommended technology | Responsibility |
|---|---|---|
| Frontend | HTML, CSS, JavaScript (or React) | Forms, upload, interview UI, report |
| Backend | Python + FastAPI | API endpoints and orchestration |
| LLM | Groq API + official `groq` Python SDK | Resume analysis, questions, feedback |
| PDF parsing | PyMuPDF or pdfplumber | Extract resume text |
| Validation | Pydantic | Validate API and LLM data |
| Database | SQLite for MVP; PostgreSQL for deployment | Sessions, questions, answers, scores |
| ORM | SQLAlchemy | Database access |
| Real-time transport | LiveKit/WebRTC as required by chosen Beyond Presence integration | Audio/video communication |
| Avatar | Beyond Presence Speech-to-Video API | Render interviewer audio as avatar video |
| Speech-to-text | Groq audio transcription where supported, or another configurable STT provider | Convert candidate speech to text |
| Text-to-speech | Configurable TTS provider | Generate interviewer audio |
| PDF report | ReportLab | Export final feedback |
| Configuration | python-dotenv / environment variables | Store secrets and settings |

A Python-only backend is compatible with a JavaScript frontend. The browser is responsible for camera/microphone access and real-time media playback.

### 8.2 High-level architecture

```text
Candidate (Browser)
   |
   | HTTPS / WebSocket / WebRTC
   v
Frontend (HTML/CSS/JS or React)
   |
   v
FastAPI Backend
   |
   +---- Session Manager ------------------ Database
   |
   +---- Resume Service
   |        |
   |        +---- PDF Parser
   |        +---- Groq Resume Parser
   |
   +---- Interview Orchestrator
   |        |
   |        +---- Groq Interview Planner
   |        +---- Groq Interviewer
   |        +---- Question / Answer State
   |
   +---- Text Mode
   |        +---- Candidate text answer
   |
   +---- Video Mode
   |        +---- Browser microphone
   |        +---- Speech-to-Text
   |        +---- Groq Interviewer
   |        +---- Text-to-Speech
   |        +---- Beyond Presence Speech-to-Video
   |        +---- Avatar stream to browser
   |
   +---- Evaluation Service
   |        +---- Groq Answer Evaluator
   |        +---- Score Calculator
   |        +---- Report Generator
   |
   v
Final Result / PDF Report
```

### 8.3 Important Beyond Presence integration decision

Beyond Presence offers more than one integration path. For this project, the recommended architecture is to use its **Speech-to-Video API** when you want Groq to remain the brain of the interviewer.

The Speech-to-Video flow is:

1. Browser captures candidate audio.
2. STT converts candidate speech to text.
3. FastAPI sends the transcript and interview context to Groq.
4. Groq generates the next interviewer response.
5. TTS converts that response into audio.
6. The generated interviewer audio is sent to Beyond Presence.
7. Beyond Presence returns the avatar video stream to the browser.

The Speech-to-Video API receives the agent's generated speech audio, not the candidate's raw microphone audio. Therefore, STT, LLM, TTS, and conversation orchestration remain part of your application.

Beyond Presence also provides Managed Agents, which can simplify deployment of a complete conversational video agent. However, confirm the exact custom-LLM integration path and account capabilities before choosing it. For maximum control over Groq prompts, evaluation, and session state, the modular Speech-to-Video path is the clearer design.

**Implementation risk:** Real-time avatar integration may require API credentials, LiveKit configuration, browser media permissions, and plan-specific usage minutes. Build and test the text interview first. If access or integration time is limited, demonstrate video mode as a separately enabled feature and keep text mode fully functional.

---

## 9. Suggested Backend Project Structure

```text
ai-interviewer/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models/
│   │   ├── session.py
│   │   ├── question.py
│   │   ├── answer.py
│   │   └── report.py
│   ├── schemas/
│   │   ├── candidate.py
│   │   ├── resume.py
│   │   ├── interview.py
│   │   └── evaluation.py
│   ├── routers/
│   │   ├── candidates.py
│   │   ├── resumes.py
│   │   ├── interviews.py
│   │   ├── video.py
│   │   └── reports.py
│   ├── services/
│   │   ├── pdf_service.py
│   │   ├── groq_service.py
│   │   ├── resume_service.py
│   │   ├── question_service.py
│   │   ├── interview_service.py
│   │   ├── speech_service.py
│   │   ├── beyond_presence_service.py
│   │   ├── evaluation_service.py
│   │   └── report_service.py
│   ├── prompts/
│   │   ├── resume_parser.txt
│   │   ├── interview_planner.txt
│   │   ├── interviewer.txt
│   │   └── answer_evaluator.txt
│   └── utils/
│       ├── file_validation.py
│       └── scoring.py
│
├── frontend/
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── assets/
│
├── uploads/                 # Private; never serve directly
├── reports/                 # Private generated reports
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

This is a suggested structure, not a requirement to create every file before the first working prototype.

---

## 10. API Requirements

All endpoints should use JSON except file upload and downloadable report responses. Prefix routes with `/api/v1`.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/sessions` | Create candidate session with name and role |
| POST | `/sessions/{id}/resume` | Upload PDF resume |
| GET | `/sessions/{id}/profile` | Retrieve extracted resume profile |
| PUT | `/sessions/{id}/profile` | Confirm or correct extracted profile |
| POST | `/sessions/{id}/plan` | Generate interview plan |
| POST | `/sessions/{id}/start` | Start interview |
| GET | `/sessions/{id}/current-question` | Get current question |
| POST | `/sessions/{id}/answers` | Submit text/transcribed answer |
| POST | `/sessions/{id}/next` | Get next question or follow-up |
| POST | `/sessions/{id}/complete` | End interview and trigger evaluation |
| GET | `/sessions/{id}/report` | Retrieve final report |
| GET | `/sessions/{id}/report.pdf` | Download PDF report |
| DELETE | `/sessions/{id}` | Delete session and associated files |

For video mode, add authenticated endpoints or short-lived connection-token generation for the media provider. Never expose a permanent Beyond Presence or LiveKit secret in frontend JavaScript.

### 10.1 Example session creation request

```json
{
  "candidate_name": "Aarav",
  "target_role": "Python Developer",
  "mode": "text",
  "difficulty": "intermediate",
  "duration_minutes": 15
}
```

### 10.2 Example resume profile response

```json
{
  "session_id": "opaque-session-id",
  "skills": ["Python", "SQL", "Git"],
  "education": [
    {
      "qualification": "B.Tech",
      "field": "Electronics and Communication Engineering"
    }
  ],
  "projects": [
    {
      "title": "Example Project",
      "summary": "Project summary extracted from the resume",
      "technologies": ["Python"],
      "uncertainties": []
    }
  ],
  "experience": [],
  "certifications": [],
  "missing_or_unclear": ["Internship duration not stated"]
}
```

### 10.3 Example evaluation response

```json
{
  "question_id": "q-001",
  "scores": {
    "relevance": 4,
    "technical_knowledge": 3,
    "reasoning": 4,
    "practical_application": 3,
    "completeness": 4
  },
  "answer_score": 70,
  "strengths": ["The answer addresses the main concept."],
  "improvements": ["Add a concrete example and explain the trade-off."],
  "evidence": ["Candidate described the main purpose of the tool."]
}
```

Examples are illustrative. IDs, field names, and score calculation should be finalised in the Pydantic schemas.

---

## 11. Data Model

### 11.1 InterviewSession

| Field | Type | Description |
|---|---|---|
| id | UUID/string | Random session identifier |
| candidate_name | String | Candidate's entered name |
| target_role | String | Target job role |
| mode | Enum | `text` or `video` |
| difficulty | Enum | `beginner`, `intermediate`, `advanced` |
| duration_minutes | Integer | Planned duration |
| status | Enum | `created`, `processing_resume`, `ready`, `in_progress`, `completed`, `failed` |
| created_at | DateTime | Creation timestamp |
| completed_at | DateTime/null | Completion timestamp |
| rubric_version | String | Evaluation rubric version |

### 11.2 Resume

| Field | Type | Description |
|---|---|---|
| id | UUID/string | Resume record ID |
| session_id | Foreign key | Associated session |
| stored_path | String | Private storage path |
| original_filename | String | Sanitised display filename |
| extracted_text | Text | Extracted resume text |
| profile_json | JSON | Structured profile |
| processing_status | Enum | Processing state |

### 11.3 InterviewQuestion

| Field | Type | Description |
|---|---|---|
| id | UUID/string | Question ID |
| session_id | Foreign key | Associated session |
| sequence | Integer | Display order |
| category | String | HR, technical, project, etc. |
| question_text | Text | Question shown to candidate |
| competency | String | Skill being assessed |
| criteria_json | JSON | Expected answer elements |
| is_follow_up | Boolean | Follow-up indicator |

### 11.4 InterviewAnswer

| Field | Type | Description |
|---|---|---|
| id | UUID/string | Answer ID |
| question_id | Foreign key | Associated question |
| answer_text | Text | Candidate answer or transcript |
| input_mode | Enum | `typed` or `speech_transcript` |
| duration_seconds | Integer/null | Optional response duration |
| submitted_at | DateTime | Submission timestamp |

### 11.5 Evaluation and Report

Store dimension scores, evidence, feedback, answer score, aggregate score, completion status, rubric version, and report creation timestamp. Keep structured evaluation data separate from the final human-readable report.

---

## 12. User Interface Requirements

### 12.1 Pages

1. **Landing page**
   - Product name and short description.
   - Start Interview button.
   - Privacy and AI-feedback disclaimer.

2. **Candidate details page**
   - Name input.
   - Target role input.
   - Continue button.

3. **Resume upload page**
   - PDF drag-and-drop / browse control.
   - File size/type guidance.
   - Upload progress and processing state.
   - Extracted profile preview.

4. **Interview setup page**
   - Text / Video selection.
   - Difficulty and duration selection.
   - Start button.

5. **Text interview page**
   - AI interviewer label/avatar.
   - Current question.
   - Answer text area.
   - Submit and End Interview buttons.
   - Progress indicator.

6. **Video interview page**
   - Avatar video area.
   - Microphone permission and connection state.
   - Live transcript or transcript panel.
   - Mute and End Interview controls.
   - Fallback to text mode.

7. **Result page**
   - Overall score.
   - Category score cards or chart.
   - Strengths and improvements.
   - Question-by-question review.
   - Download report and Retake buttons.

### 12.2 Accessibility and usability

- Use readable contrast and keyboard-accessible controls.
- Label all inputs and buttons.
- Provide captions/transcripts for spoken interviewer content where feasible.
- Do not rely on colour alone to communicate scores or errors.
- Provide clear permission and connection error messages.
- Make text mode a first-class alternative, not a degraded afterthought.

---

## 13. Non-Functional Requirements

### Performance
- Keep resume parsing and LLM calls asynchronous where appropriate.
- Display progress states for longer operations.
- Apply request timeouts and bounded retries.
- Avoid sending the full conversation history when a concise summary is sufficient.
- Keep model, token, and file-size limits configurable.

### Reliability
- Persist each submitted answer before requesting the next question.
- Handle provider rate limits, timeouts, and unavailable models.
- Use a fallback question bank if question generation fails.
- Use deterministic score calculation in Python rather than asking the LLM to calculate the final weighted total.
- Log technical failures without logging secrets or unnecessary personal data.

### Security
- Keep API keys in environment variables or a secrets manager.
- Add `.env` to `.gitignore`.
- Validate and limit uploads.
- Use generated filenames and private storage.
- Add rate limiting to upload and LLM endpoints.
- Apply session ownership checks.
- Use HTTPS in deployment.
- Avoid exposing stack traces to users.
- Use short-lived tokens for real-time media connections.
- Keep dependency versions pinned and update them deliberately.

### Privacy
- Explain why the resume and answers are processed.
- Obtain consent before uploading or processing a resume.
- Do not use candidate data to train a model.
- Send only the minimum necessary resume content to the LLM provider.
- Define a retention period and allow deletion.
- Avoid collecting video recordings unless essential; the avatar stream is not the same as recording the candidate.
- If recording is added later, obtain explicit consent and explain storage, access, and deletion.
- Review the privacy terms of Groq, Beyond Presence, and any STT/TTS provider before public deployment.

### Scalability
- Use PostgreSQL and object storage if moving beyond a single-user demonstration.
- Add background jobs for resume processing and report generation if needed.
- Limit concurrent video sessions according to provider plan limits.

---

## 14. Error Handling

| Scenario | Expected behaviour |
|---|---|
| Invalid PDF | Show a clear validation error and allow re-upload |
| Scanned PDF / no text | Explain that text could not be extracted; offer role-only interview or future OCR |
| Groq rate limit | Show temporary issue, retry with backoff, preserve session |
| Groq malformed JSON | Validate, attempt one repair, then use fallback |
| Beyond Presence unavailable | Offer retry or switch to text mode |
| Microphone permission denied | Explain browser permission steps and offer text mode |
| STT failure | Allow retry or type the answer |
| TTS failure | Display interviewer response as text and continue if possible |
| Candidate closes tab | Restore session from saved state where possible |
| Report generation fails | Preserve evaluation data and allow report regeneration |

---

## 15. Testing and Acceptance Plan

### 15.1 Unit tests

- Candidate input validation.
- PDF type, size, and signature validation.
- PDF text extraction.
- Pydantic schema validation.
- Score formula and boundary values.
- Session status transitions.
- File deletion and retention logic.

### 15.2 Integration tests

- Resume upload → extraction → profile generation.
- Profile → interview plan generation.
- Answer submission → follow-up/next question.
- Interview completion → evaluation → report.
- Video provider connection and avatar playback.
- Provider failure → text fallback.

### 15.3 End-to-end test scenarios

1. Candidate uploads a valid text-based PDF and completes a text interview.
2. Candidate uploads an invalid file and receives a clear error.
3. Candidate uploads a scanned PDF and is informed that extraction is unavailable.
4. Candidate has a resume with no projects; the system does not invent projects.
5. Candidate gives a short but correct answer and is not penalised merely for being concise.
6. Candidate gives an irrelevant answer and receives a low relevance score with an explanation.
7. Candidate attempts prompt injection in an answer; scoring remains tied to the rubric.
8. Groq is rate-limited; the session is preserved and the user sees a retry message.
9. Beyond Presence fails; the candidate can continue in text mode.
10. Candidate ends early; the report is marked partial and provisional.
11. Candidate deletes a session; associated resume and session data are deleted according to the application's retention design.

### 15.4 Definition of Done

The MVP is complete when:
- A candidate can enter details, upload a PDF, and see a parsed profile.
- A candidate can complete a full text interview.
- Questions are relevant to both the role and resume where information is available.
- Answers are stored and evaluated using the defined rubric.
- A final report with a score out of 100 is generated.
- The application handles invalid files and LLM failures gracefully.
- API keys are not exposed in frontend code or source control.
- The video integration either works end-to-end or is clearly isolated behind a feature flag with a working text fallback.

---

## 16. Development Milestones

A suggested 6-week plan for an individual student project:

| Week | Deliverable |
|---|---|
| 1 | Requirements finalisation, UI wireframes, FastAPI setup, database and session creation |
| 2 | PDF upload, validation, text extraction, Groq resume profile |
| 3 | Interview plan generation, text interview, transcript persistence |
| 4 | Evaluation rubric, score calculation, result page, PDF report |
| 5 | Beyond Presence integration, STT/TTS pipeline, video fallback |
| 6 | Testing, security/privacy checks, bug fixes, deployment, project documentation and demo |

If the video integration takes longer, prioritise a polished and complete text MVP and demonstrate the video integration as an extension.

---

## 17. Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Free Groq limits change or are exceeded | Interview generation/evaluation may stop | Keep model configurable, add rate-limit handling, cache where appropriate, and provide fallback questions |
| LLM produces incorrect resume facts | Irrelevant or misleading questions | Use fact-only extraction, profile confirmation, and uncertainty fields |
| LLM scoring varies | Inconsistent feedback | Fixed rubric, structured output, rubric versioning, deterministic aggregation, manual test set |
| Resume contains prompt injection | Model behaviour may be manipulated | Treat resume and answers as untrusted data; isolate instructions and validate outputs |
| Beyond Presence access or pricing changes | Video feature unavailable or costly | Keep provider integration modular and text mode independent |
| STT/TTS latency | Awkward conversation | Show listening/thinking/speaking states; use short responses and configurable providers |
| Candidate network is unstable | Video interview interruption | Reconnect handling and switch-to-text option |
| Sensitive resume data is exposed | Privacy harm | Private storage, minimal retention, deletion, secrets management, access checks |

---

## 18. Demo Plan

A strong academic demonstration should show the complete product journey:

1. Open the landing page.
2. Enter a candidate name and “Python Developer” as the role.
3. Upload a sample PDF resume.
4. Show the extracted skills and project summary.
5. Choose text interview and answer several questions.
6. Show a resume-based follow-up question.
7. Complete the interview.
8. Display the score, rubric breakdown, strengths, and improvement areas.
9. Download the report.
10. If Beyond Presence integration is available, repeat a short video-mode interaction and demonstrate text fallback.

Use a sample resume created for testing or a resume whose owner has consented to its use. Do not display real personal data during a public demo without permission.

---

## 19. Assumptions and Open Decisions

The following decisions should be confirmed during implementation:

- **Application format:** This PRD assumes a browser-based web application.
- **Frontend:** Python is used for backend logic; HTML/CSS/JavaScript or React is recommended for the browser interface.
- **Interview language:** English for the MVP.
- **PDF support:** Text-based PDFs for the MVP; OCR is optional future scope.
- **Authentication:** No full user account system is required for the first demonstration; secure session IDs are required.
- **Video architecture:** Speech-to-Video is recommended to keep Groq as the interviewer LLM.
- **Speech services:** STT and TTS providers must be selected and tested separately.
- **Scoring:** Scores are coaching feedback and not a hiring recommendation.
- **Provider plans:** Groq and Beyond Presence limits, model availability, and pricing must be checked at implementation time.

---

## 20. Official Technical References

Use the official documentation as the source of truth for current API behaviour, model names, limits, pricing, and SDK versions.

- Groq Python SDK and setup: https://console.groq.com/docs/quickstart
- Groq text generation: https://console.groq.com/docs/text-chat
- Groq API reference: https://console.groq.com/docs/api-reference
- Beyond Presence developer introduction: https://docs.bey.dev/get-started
- Beyond Presence Speech-to-Video integration: https://docs.bey.dev/integrations/voice-agents
- Beyond Presence web/mobile integration: https://docs.bey.dev/integrations/web
- Beyond Presence pricing: https://www.beyondpresence.ai/pricing
- Beyond Presence Help Center / FAQ: https://www.beyondpresence.ai/help-center

**Provider note:** Groq may offer free developer usage subject to current plan limits and policies; do not assume unlimited free inference. Beyond Presence currently advertises a free tier with usage limits, but video minutes, concurrency, and features are plan-dependent. Confirm the live terms before committing to a public deployment.

---

## 21. Final Product Definition

AI Interviewer is a resume-aware mock-interview web application built with a Python backend. It uses Groq to understand resumes, generate role-specific questions, conduct adaptive conversations, and evaluate answers. It supports a text interview as the reliable core experience and a video interview mode powered by Beyond Presence, connected through a speech-to-text → Groq → text-to-speech → avatar pipeline.

The product's primary output is not merely a score. It is an explainable practice report that helps candidates understand what they answered well, where their knowledge or explanation was weak, and what they should practise next.
