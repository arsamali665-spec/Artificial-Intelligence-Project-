# AI-Powered Career Guidance and Personalized Pathway Recommendation System

## 1. Project Overview

The AI-Powered Career Guidance and Personalized Pathway Recommendation System is a student-focused application designed to help intermediate and university students explore suitable career options.

The system analyzes a student's interests, skills, academic subjects, education level and preferred working style. Based on this information, it recommends relevant careers and provides guidance about the skills and qualifications required to pursue them.

The project covers career opportunities in Pakistan as well as international career pathways.

## Team Members

| Name | Student ID |
|---|---|
| Muhammad Arsam Arif | F2023376239 |
| Meekal Asif | F2024376309 |
| Malik Muhammad Shehryar | F2024376531 |

## 2. Project Objectives

- Help students identify career options that match their personal profiles.
- Provide personalized career recommendations.
- Explain why particular careers are recommended.
- Identify skills that students need to develop.
- Suggest learning and qualification pathways.
- Demonstrate the practical application of Artificial Intelligence techniques.

## 3. Main Features

- **Career Recommendations:** Matches student profiles with available occupations.
- **Personalized Matching:** Considers skills, interests, subjects, education and work preferences.
- **Career Explanations:** Provides understandable reasons behind recommendations.
- **Career Rules:** Uses IF–THEN rules to identify relevant career options.
- **Career Constraints:** Allows career recommendations to be filtered using selected conditions.
- **Skill Pathway Planning:** Identifies a possible sequence for developing the skills required for a career.
- **Learning Resources:** Provides resources that can help students develop relevant skills.

## 4. Artificial Intelligence Techniques

The project implements four AI approaches:

### 4.1 Weighted Profile Matching

The recommendation engine compares a student's profile with career requirements using weighted factors:

| Factor | Weight |
|---|---:|
| Skills | 35% |
| Interests | 30% |
| Academic Subjects | 20% |
| Education | 10% |
| Work Style | 5% |

The system calculates matching scores to rank career recommendations. Education is treated as a soft matching factor rather than an absolute restriction.

### 4.2 Constraint Satisfaction Problem (CSP)

The system uses a backtracking approach to select career recommendations while considering constraints such as:

- Allowed and excluded career fields.
- Excluded occupations.
- Minimum matching score.
- Maximum recommendations per field.
- Required career fields.

### 4.3 Rule-Based Expert System

The system uses IF–THEN rules to evaluate student information and identify careers that may be suitable.

These rules also help explain the reasoning behind career suggestions.

### 4.4 A* Search Algorithm

The A* search algorithm is used for skill pathway planning. It helps identify a sequence of skills that a student may need to acquire to move towards a selected career, while considering skill prerequisites.

## 5. Technology Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Data Storage:** JSON
- **Data Visualization:** Plotly
- **AI Implementation:** Python-based algorithms and logic
- **Development Environment:** GitHub Codespaces / Visual Studio Code

## 6. Project Structure

```text
Artificial-Intelligence-Project/
│
├── app.py
│
├── ai_engine/
│   ├── __init__.py
│   ├── knowledge_base.py
│   ├── recommendation_engine.py
│   ├── constraints.py
│   ├── career_rules.py
│   └── pathway_search.py
│
├── data/
│   ├── careers.json
│   ├── skills.json
│   ├── subjects.json
│   ├── qualification_pathways.json
│   ├── learning_resources.json
│   └── sources.json
│
├── README.md
├── requirements.txt
├── AGENTS.md
├── DECISIONS.md
├── FLOW.md
├── AI_USAGE.md
├── CONTRIBUTING.md
└── REFLECTION.md
```

*The documentation and configuration files listed above will be added as the project is completed.*

## 7. Installation and Execution

### Prerequisites

No Python installation or additional packages are required to run the Windows application.

### Download and Run the Application

1. Open the project's GitHub repository.
2. Go to the **Releases** section.
3. Download the Windows application ZIP file from the latest release.
4. Extract the downloaded ZIP file to a folder on your computer.
5. Open the extracted folder and locate `CareerGuidance.exe`.
6. Double-click `CareerGuidance.exe` to start the application.
7. Wait for the application to start. A terminal window will remain open while the application is running.
8. Open your web browser and enter the following address:

   `http://localhost:8501`

The Career Guidance application will then open in your browser.

**Important:** Keep the application running in the terminal window while using the website. Closing that window will stop the application.

## 8. Dataset Overview

The project uses locally stored JSON datasets containing:

- 72 occupations across 18 major career fields.
- 23 skills.
- 29 academic subjects.
- 4 qualification pathways.
- 13 learning resources.
- 5 reference organizations.

These datasets are bundled with the application and provide the information used by the recommendation engine and other AI components.

## 9. Project Limitations

- Career recommendations depend on the quality and coverage of the available datasets.
- Subject requirements are indicative and should not be treated as official university admission requirements.
- International qualification and employment requirements vary between countries.
- Regulated professions may require additional qualifications, licensing or professional registration.
- Learning resource availability and pricing may change over time.

Students should verify important educational and professional requirements through official sources.

## 10. Future Improvements

- Expand the career database.
- Add more verified educational and professional resources.
- Improve recommendation accuracy using evaluation results.
- Add additional career fields and qualification pathways.
- Improve the system through feedback from actual users.

## 11. Academic Project Information

**Project Title:** AI-Powered Career Guidance and Personalized Pathway Recommendation System

**Course:** Introduction to Artificial Intelligence

**Institution:** University of Management and Technology (UMT)

**Project Type:** Semester Project

## Team Members

| Name | Student ID |
|---|---|
| Muhammad Arsam Arif | F2023376239 |
| Meekal Asif | F2024376309 |
| Malik Muhammad Shehryar | F2024376531 |

---

