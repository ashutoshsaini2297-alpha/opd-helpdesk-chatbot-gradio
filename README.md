# OPD Help-Desk Chatbot (Prompt-Based Prototype)

**Course:** Prompt Engineering, AI & ML | MBA Healthcare, Chitkara Business School | Day 1
**Author:** Ashutosh Saini

## Scope
A multilingual (English, Hindi and Punjabi) informational OPD help-desk prototype. It can explain registration steps, departments and general navigation. It must not diagnose, recommend medicines or interpret symptoms.

## Safety behaviour
- For emergencies, advise contacting local emergency services (India: 112; verify local facility procedures before deployment).
- Route clinical questions to a qualified clinician.
- Never request or store patient identifiers.

## Files
- `app.py` — local Gradio prototype using a safe rule-based response layer; no API key required.
- `system_prompt.md` — prompt and guardrails.
- `prompt_log_day1.csv` — test log template.
- `notebooklm_source_pack_day1.md` — project review questions.

## Run
`pip install -r requirements.txt` then `python app.py`.

## Status
Prototype only. Not clinically validated and not approved for live hospital use.
