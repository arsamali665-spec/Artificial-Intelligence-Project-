# AI-Powered Career Guidance and Personalized Pathway Recommendation System

## 1. Project Overview

Choosing the right career can be difficult for students, especially when they are unsure about their interests, abilities, academic qualifications, and future opportunities.

The **AI-Powered Career Guidance and Personalized Pathway Recommendation System** is designed to help intermediate and university students identify suitable career options based on their educational background, skills, interests, and personal preferences.

The system will analyze student information, recommend relevant careers, identify missing skills, and generate personalized learning pathways to help students work towards their selected careers.

## 2. Project Objectives

The main objectives of this project are:

- Analyze students' academic backgrounds, skills, and interests.
- Recommend suitable career options based on individual profiles.
- Evaluate career eligibility using predefined constraints.
- Identify skill gaps between current abilities and career requirements.
- Generate personalized learning roadmaps.
- Allow students to compare different career options.
- Provide explanations for recommendations and decisions.

## 3. Target Audience

The system is intended for:

- Intermediate students planning their higher education.
- University students exploring career opportunities.
- Students who want to identify their strengths and skill gaps.
- Students who need guidance on developing skills for a particular career.

## 4. Main Features

The planned system will include the following features:

### Student Profile Management
Collect educational information, academic performance, skills, interests, and personal preferences.

### Career Recommendation
Analyze student profiles and recommend suitable career options with explanations.

### Career Eligibility Analysis
Evaluate whether students meet the academic and skill requirements of different careers.

### Skill Gap Analysis
Identify the skills a student currently lacks for a selected career.

### Personalized Learning Roadmap
Generate an ordered learning pathway containing required skills, learning resources, and practical projects.

### Career Comparison
Allow students to compare career options based on qualifications, required skills, and preparation requirements.

### Progress Tracking
Allow students to update their skills and learning progress and receive updated recommendations.

## 5. Artificial Intelligence Concepts

The project will implement the following AI concepts studied in the Introduction to Artificial Intelligence course:

| AI Concept | Planned Application |
|---|---|
| Intelligent Agents and PEAS | Analyze student profiles and generate career guidance |
| Constraint Satisfaction Problems (CSP) | Evaluate career requirements and student constraints |
| A* Search Algorithm | Find suitable learning pathways |
| Logic and Knowledge Representation | Apply career rules and explain recommendations |

Each concept will be implemented as a working component of the system.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | User interface |
| SQLite | Database management |
| NetworkX | Graph representation and pathway search |
| Google OR-Tools | Constraint optimization |
| Pytest | Testing |
| Git and GitHub | Version control and collaboration |

## 7. System Architecture

The system will follow a modular architecture consisting of:

1. **User Interface:** Collects student information and displays results.
2. **Input Processing:** Validates and prepares student data.
3. **AI Reasoning Engine:** Performs career analysis and recommendation tasks.
4. **Career Knowledge Database:** Stores careers, qualifications, skills, and learning resources.
5. **Learning Pathway Generator:** Generates suitable sequences of learning activities.
6. **Results Module:** Displays career recommendations, explanations, skill gaps, and roadmaps.

## 8. Project Evaluation

The system will be evaluated using test student profiles and comparison with a basic keyword-based career recommendation approach.

Evaluation will include:

- Relevance of career recommendations.
- Correctness of eligibility and constraint checking.
- Learning pathway validity.
- A* search performance.
- Execution time.
- Comparison between the proposed system and the baseline approach.

Actual test results will be documented after implementation.

## 9. Project Team

**Team Size:** 3 Members

| Member | Responsibility |
|---|---|
| Member 1 | Student profiles, database, and user interface |
| Member 2 | Career recommendation, CSP, and logic engine |
| Member 3 | A* search, learning roadmaps, and evaluation |

All team members will participate in integration, testing, documentation, and project understanding.

## 10. Project Requirements

- Python 3.10 or later
- Git
- Required Python packages listed in `requirements.txt`

Additional installation and execution instructions will be provided as development progresses.

## 11. Project Structure

The planned repository structure is:

```text
AI-Career-Guidance-System/
│
├── README.md
├── requirements.txt
├── .gitignore
├── AGENTS.md
├── DECISIONS.md
├── FLOW.md
├── AI_USAGE.md
├── CONTRIBUTING.md
├── REFLECTION.md
│
├── app/
│   ├── main.py
│   ├── components/
│   └── pages/
│
├── ai_engine/
│   ├── agent.py
│   ├── career_recommendation.py
│   ├── csp_engine.py
│   ├── astar_search.py
│   └── knowledge_base.py
│
├── database/
│   ├── database.py
│   └── schema.sql
│
├── data/
│   ├── careers.json
│   ├── skills.json
│   └── learning_resources.json
│
├── tests/
│
└── docs/
    ├── architecture.md
    ├── test_cases.md
    └── evaluation.md
```

The structure may be adjusted as development progresses.

## 12. Project Status

**Current Status:** Planning and initial setup.

The project will be developed incrementally. Each module will be implemented, tested, and integrated before moving towards the final application.

## 13. Academic Context

**Course:** Introduction to Artificial Intelligence  
**Project Type:** Complex Computing Problem (CCP)  
**Institution:** University of Management and Technology (UMT)

---

*This project is developed for academic purposes as part of the Introduction to Artificial Intelligence course.*
