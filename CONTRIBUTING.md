# Contributing to the Project

**Project:** AI-Powered Career Guidance and Personalized Pathway Recommendation System

## 1. Team members and responsibilities
| Team member | Student ID | Main responsibility |
|---|---|---|
| Malik Muhammad Shehryar | F2024376531 | AI algorithm development |
| Mekaal Asif | F202437630 | Project documentation |
| Muhammad Arsam Arif | F2023376239 | Frontend development and Streamlit interface |

These are the team's stated primary responsibilities. Team members should also understand the overall application.

## 2. Main contribution areas
- **Frontend and integration:** Streamlit pages, navigation, assessment flow and result presentation.
- **AI algorithms:** weighted recommendation, constraint-based shortlist selection, rule-based career evaluation and A* skill-pathway search.
- **Documentation:** project overview, architecture and flow explanations, design decisions, AI-use disclosure, contribution record and reflection.

## 3. Project structure
- `app.py` — Streamlit interface and application flow.
- `ai_engine/` — AI algorithms and knowledge-base access.
- `data/` — JSON records used by the application.
- `tests/` — automated checks, where present.
- `assets/` — supporting interface assets, where present.
- `*.md` — technical and project documentation.

## 4. Development guidelines
1. Make focused changes that address a clear requirement.
2. Preserve existing functionality and visual design unless a change is intended.
3. Keep AI logic in the appropriate module.
4. Keep JSON data valid and preserve referenced IDs.
5. Check career, skill, subject and resource references.
6. Explain assumptions and limitations accurately.
7. Run relevant checks before describing a change as verified.

## 5. Git collaboration
Use meaningful commit messages, for example:
```text
Improve career assessment flow
Add prerequisite handling to pathway search
Update career knowledge-base records
Document recommendation constraints
```
The course instructions specify at least 20 meaningful commits and contributions from all three team members. Commit history should represent genuine work; do not create artificial commits merely to increase the count.

## 6. Running the project
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
The application is normally available at `http://localhost:8501`.

## 7. Before submission
Confirm the repository contains the final source code and data, check that documentation matches the implementation, check the application and relevant tests, confirm each member's contribution is represented accurately, and remove temporary files and credentials.
