# DECISIONS.md

# Project Design and Technical Decisions

**Project:** AI-Powered Career Guidance and Personalized Pathway Recommendation System

## 1. Selection of Project Topic

We selected an AI-powered career guidance system because many students face difficulty choosing careers that match their interests, academic backgrounds and abilities.

A career recommendation system provides an opportunity to apply Artificial Intelligence to a practical educational problem.

## 2. Selection of Python

Python was selected as the primary programming language because:

- It has a simple and readable syntax.
- It supports the implementation of AI algorithms.
- It provides useful libraries for data processing and application development.
- It allows the AI logic to be organized into separate modules.

## 3. Selection of Streamlit

Streamlit was selected for the user interface because:

- It allows applications to be developed directly in Python.
- It provides interactive input controls.
- It supports charts and data visualization.
- It reduces the amount of frontend development required.

## 4. Selection of JSON for Data Storage

JSON was selected to store career information, skills, subjects, qualification pathways and learning resources.

Reasons:

- It is lightweight and easy to read.
- It supports structured data.
- It can be accessed directly through Python.
- It does not require a separate database server for this project.

## 5. Selection of AI Techniques

### 5.1 Weighted Profile Matching

We selected weighted matching because different student characteristics have different levels of importance when identifying suitable careers.

The system gives the highest weights to skills and interests, followed by academic subjects, education and work style.

This approach produces ranked recommendations rather than relying on a single matching condition.

### 5.2 Constraint Satisfaction Problem

CSP was selected because students may have specific preferences or restrictions.

For example, a student may want to exclude certain career fields or receive recommendations from particular fields.

Backtracking allows the system to search for a shortlist that satisfies the selected constraints.

### 5.3 Rule-Based Expert System

A rule-based approach was selected because career guidance often involves identifiable relationships between student characteristics and career requirements.

IF–THEN rules make these relationships understandable and allow the system to explain some of its recommendations.

### 5.4 A* Search Algorithm

A* was selected for skill pathway planning because reaching a career goal may require learning several skills in a particular order.

The algorithm searches for a suitable path while considering the cost of reaching a state and an estimate of the remaining cost.

## 6. Why Multiple AI Techniques Were Used

A single algorithm would not cover every requirement of the system.

Each technique performs a different task:

| Technique | Main Responsibility |
|---|---|
| Weighted Matching | Ranks suitable careers |
| CSP with Backtracking | Selects careers under constraints |
| Rule-Based System | Evaluates career-related conditions |
| A* Search | Plans skill development pathways |

Combining these techniques provides different forms of AI-based reasoning within one application.

## 7. Design Trade-offs

- Weighted matching is understandable and easy to adjust, but its results depend on the selected weights.
- CSP provides controlled recommendations, but strict constraints may reduce the number of available results.
- Rule-based reasoning is explainable, but its coverage depends on the rules written by the developers.
- A* can find suitable paths when its search and heuristic are properly designed, but performance depends on the size and structure of the skill network.
- JSON is simple for a project of this size, but it is less suitable for large-scale multi-user data management than a database.

## 8. Final Design Decision

The project uses a modular architecture in which the Streamlit application handles user interaction while separate Python modules implement the AI techniques.

Career and educational information is maintained in JSON datasets.

This structure makes the project easier to understand, test and extend.
