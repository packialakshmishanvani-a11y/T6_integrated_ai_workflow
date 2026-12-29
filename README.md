# T6 — Integrated AI Workflow

**MEGSYRA | Domain:** AI/ML & Generative AI | **Domain ID:** 26T-M2-AIML

## Aim
Integrate a Streamlit user interface, input validation, LLM service calls, error handling, session state, and output display into one end-to-end AI workflow.

## Architecture
`User → Streamlit UI → validation → task prompt → LLM API → session state → result display`

## Project Structure
```text
.
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── T6_integrated_ai_workflow.pdf
```

## Setup & Run
```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set OPENAI_API_KEY
streamlit run app.py
```

## Expected Results
- UI displays task selector (`Question answering` / `Summarization`), text area, and action button.
- Empty or very short input (`< 3` chars) triggers a validation warning.
- API errors display a safe error message without exposing secrets.
