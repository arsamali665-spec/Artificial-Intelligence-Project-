# Contributing to CareerGuide AI

This guide explains how the project team should make, review, and submit changes to the **AI-Powered Career Guidance and Personalized Pathway Recommendation System**.

It is written for the three members of the semester project team.

## 1. Before Making a Change

1. Make sure you have the latest project version.
2. Read the relevant sections of `README.md` and `AGENTS.md`.
3. Identify which part of the project your task affects:
   - `app.py` — Streamlit interface and page flow.
   - `ai_engine/` — recommendation, constraints, rules, and pathway-search logic.
   - `data/` — career, skill, subject, qualification, resource, and source records.
   - `tests/` — automated checks.
   - Markdown files — project documentation.
4. Keep changes focused. Avoid modifying unrelated parts of the application.

## 2. Suggested Team Responsibilities

Assign responsibilities according to the work each member actually performs. This is a planning template, not a record of completed contributions.

| Work area | Assigned member |
|---|---|
| Streamlit interface and integration | [Team member name] |
| AI algorithms and testing | [Team member name] |
| Knowledge-base data and documentation | [Team member name] |

All three members should contribute meaningful work and understand the complete system. Update this table if responsibilities are shared or change during development.

## 3. Change and Review Process

For each task:

1. Describe the issue or improvement before editing.
2. Make the smallest change that solves the task.
3. Check that the change follows the existing project structure.
4. Run the application or relevant tests.
5. Review the result and check for unintended effects.
6. Ask another team member to review important changes where possible.
7. Record the change in a clear Git commit.

Do not commit code that knowingly breaks an existing feature.

## 4. Git Commit Guidelines

Use meaningful commit messages that describe the actual change.

Examples:

```text
Add career assessment validation
Improve recommendation evidence display
Fix prerequisite handling in pathway search
Add knowledge-base validation tests
Update project setup instructions
```

Avoid unclear messages such as `update`, `changes`, `final`, or `work`.

The project requirements call for at least 20 meaningful commits and contributions from all three team members. Commit history should reflect genuine, separate pieces of work; do not create artificial commits merely to increase the count.

## 5. Coding Guidelines

### Python

- Use clear function and variable names.
- Keep functions focused on one responsibility.
- Handle missing or invalid input where appropriate.
- Avoid duplicating logic that already exists in a project module.
- Add comments where they explain a decision or non-obvious step.
- Preserve existing behavior unless the task requires a deliberate change.

### Knowledge-base data

- Keep JSON valid and consistently structured.
- Use existing IDs when referring to careers, skills, and other records.
- Check that career skill IDs and subject names refer to records that exist.
- Do not present indicative career guidance as official admission or licensing requirements.
- Record reliable sources for factual information and verify requirements with the relevant institution or authority.

### Interface

- Preserve the existing page structure and visual design unless a redesign is agreed by the team.
- Keep labels and explanations understandable to students.
- Make it clear when a result is guidance rather than a guaranteed outcome.

## 6. Running and Checking the Project

Install the listed dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application from the project root:

```bash
python -m streamlit run app.py
```

Check the main workflow:

- The application starts and loads its JSON data.
- The assessment accepts education, subject, skill, and interest answers.
- Career recommendations appear after assessment completion.
- Recommendation constraints produce a shortlist.
- Rule-based explanations appear for evaluated careers.
- Skills analysis identifies listed skill gaps.
- The roadmap produces a learning sequence or a clear status message.
- The application handles missing or invalid data with a useful error message.

Run the automated test suite if tests are available:

```bash
python -m pytest
```

Only report tests as passed when they have actually been run successfully.

## 7. Documentation Updates

When a change affects the system, update the relevant documentation:

- `README.md` if setup steps or user-facing features change.
- `FLOW.md` if application flow or module interaction changes.
- `DECISIONS.md` if an important design decision changes.
- `AI_USAGE.md` if the team's use of AI tools changes.
- Tests if behavior or expected outputs change.

## 8. Before Submission

- Confirm that all team members have made genuine contributions.
- Review the Git history and ensure commit messages are meaningful.
- Run the application and available tests.
- Remove temporary files and unused code.
- Check that documentation matches the final implementation.
- Make sure every team member can explain the AI techniques and demonstrate the project independently.
