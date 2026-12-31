# Repository Guidance for AI Coding Agents and Contributors

## Project purpose
This repository contains the **AI-Powered Career Guidance and Personalized Pathway Recommendation System**, developed for the Introduction to Artificial Intelligence course at UMT.

## Repository map
- `app.py`: Streamlit configuration, page navigation, assessment, dashboard and presentation.
- `ai_engine/knowledge_base.py`: loads and validates JSON knowledge-base records.
- `ai_engine/recommendation_engine.py`: calculates weighted career-profile matches.
- `ai_engine/constraints.py`: creates a shortlist using constraints and backtracking.
- `ai_engine/career_rules.py`: evaluates career alignment using explicit rules.
- `ai_engine/pathway_search.py`: performs A* search for a skill pathway.
- `data/`: career, skill, subject, qualification, resource and source records.
- `tests/`: automated tests, where present.
- `assets/`: supporting interface assets, where present.

## Development rules
1. Preserve the current application structure and established visual design unless a requested change requires otherwise.
2. Keep UI code in `app.py` and reusable AI logic in the appropriate `ai_engine` module.
3. Keep knowledge-base records in JSON; do not hard-code new career or skill records into the interface.
4. Preserve existing IDs and check references between careers, skills, subjects and resources.
5. Use clear names and focused functions.
6. Handle missing or invalid data with a clear message or validation result.
7. Do not claim a test passed unless it was actually run.
8. Do not describe a recommendation as guaranteed career success or official eligibility.
9. Do not add credentials, API keys or private student information to source control.
10. Avoid unrelated refactoring when making a focused change.

## AI implementation boundaries
- Weighted matching uses skills 35%, interests 30%, subjects 20%, education 10%, work style 5%.
- Education is a soft matching signal, not a formal eligibility gate.
- CSP shortlist selection applies constraints passed to the selector; document the UI-exposed subset accurately.
- Rule-based explanations reflect checks in `career_rules.py`.
- A* pathway search must preserve skill prerequisites.
- Do not claim machine-learning model training: the current system uses matching, search, constraints and rules.

## Running the project
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Before submitting a change
Run relevant tests where available, start the app and check the affected workflow, confirm JSON files remain valid, update documentation if behavior changes, and use a meaningful Git commit message.
