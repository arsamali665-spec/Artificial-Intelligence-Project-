# AGENTS.md

## Project Instructions

This repository contains the AI-Powered Career Guidance and Personalized Pathway Recommendation System.

AI coding assistants must follow these instructions when contributing to the project.

## 1. General Rules

- Use Python as the primary programming language.
- Keep the code simple, readable, and modular.
- Avoid unnecessary complexity.
- Do not add features outside the agreed project scope without discussion.
- Explain important implementation decisions.
- Ensure that all code can be understood by the student team.

## 2. Project Architecture

Keep different responsibilities in separate modules:

- `app/` — User interface and application pages.
- `ai_engine/` — AI algorithms and reasoning components.
- `database/` — Database connection and schema.
- `data/` — Career, skill, and learning-resource data.
- `tests/` — Automated tests.
- `docs/` — Technical documentation and evaluation.

Do not put the entire application in a single Python file.

## 3. AI Implementation Requirements

The system must implement these AI concepts as working components:

1. Intelligent Agents and PEAS.
2. Constraint Satisfaction Problems (CSP).
3. A* Search Algorithm.
4. Logic and Knowledge Representation.

Do not simply describe these algorithms in documentation. They must be used by the actual application.

## 4. Coding Standards

- Use meaningful variable and function names.
- Add comments where logic may be difficult to understand.
- Use functions to avoid unnecessary code repetition.
- Handle invalid or missing user input.
- Keep database operations separate from recommendation logic.
- Avoid hardcoding values that should come from the database or data files.

## 5. Testing

- Test each module before integrating it.
- Include normal, invalid, and edge-case inputs.
- Fix errors before adding further features.
- Do not claim that a feature works unless it has been tested.

## 6. AI-Assisted Development

When using an AI coding assistant:

- Understand the code before accepting it.
- Review generated code for errors and unnecessary complexity.
- Record significant prompts, decisions, corrections, and limitations in `AI_USAGE.md`.
- Do not accept generated code blindly.
- Never include passwords, API keys, or private credentials in the repository.

## 7. Git and Collaboration

- Use meaningful commit messages.
- Do not create artificial commits just to increase the commit count.
- Keep changes focused on specific features or fixes.
- Test code before committing.
- Coordinate changes with other team members.

## 8. Important Restrictions

- Do not fabricate career information, qualifications, or evaluation results.
- Keep recommendations explainable.
- Clearly distinguish eligibility requirements from personal preferences.
- Do not present recommendations as guaranteed career outcomes.
- Use appropriate and safe data sources.

## 9. Development Approach

Follow this sequence:

1. Understand the requirements.
2. Design the module.
3. Implement the functionality.
4. Test the implementation.
5. Review and document the work.
6. Commit the changes to GitHub.
