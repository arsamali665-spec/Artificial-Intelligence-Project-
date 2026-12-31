# AGENTS.md

## Project Information

**Project:** AI-Powered Career Guidance and Personalized Pathway Recommendation System

**Course:** Introduction to Artificial Intelligence

**Institution:** University of Management and Technology (UMT)

## 1. Project Purpose

This project is designed to provide personalized career guidance to intermediate and university students.

The application evaluates student profiles and recommends suitable career options using different Artificial Intelligence techniques.

## 2. Project Structure

```text
project/
│
├── app.py
├── ai_engine/
└── data/
```

### Main Components

- `app.py`: Main Streamlit application and user interface.
- `ai_engine/`: Contains the Python implementations of the AI algorithms.
- `data/`: Contains JSON datasets used by the application.

## 3. AI Engine Modules

The AI engine is divided into separate modules:

- `knowledge_base.py`: Loads and provides access to career and educational datasets.
- `recommendation_engine.py`: Calculates weighted career matching scores.
- `constraints.py`: Implements constraint-based career selection using backtracking.
- `career_rules.py`: Applies IF–THEN rules to evaluate career suitability.
- `pathway_search.py`: Uses A* search to generate skill development pathways.

## 4. Development Guidelines

When modifying the project:

1. Keep the user interface and AI logic separate.
2. Use Python for AI implementations.
3. Keep datasets in JSON format.
4. Avoid duplicating existing functionality.
5. Use meaningful variable and function names.
6. Keep functions focused on specific tasks.
7. Handle missing or invalid data safely.
8. Preserve existing application functionality when making changes.

## 5. AI Implementation Guidelines

### Weighted Recommendation Engine

Use the established weights:

- Skills: 35%
- Interests: 30%
- Academic subjects: 20%
- Education: 10%
- Work style: 5%

### Constraint Satisfaction

The CSP implementation should respect the selected filters and constraints, using backtracking to generate a valid shortlist.

### Rule-Based System

Career rules should use understandable IF–THEN conditions and provide explanations for their results.

### A* Pathway Search

The pathway algorithm should consider skill prerequisites and search for a suitable sequence of skill development steps.

## 6. Dataset Guidelines

- Store structured information in JSON files.
- Maintain consistent field names and data types.
- Avoid unnecessary duplicate records.
- Keep career descriptions and requirements understandable.
- Distinguish indicative guidance from officially verified requirements.
- Keep source references where applicable.

## 7. Testing Guidelines

Changes should be checked for:

- Correct dataset loading.
- Valid student profile handling.
- Correct career recommendation results.
- Proper constraint handling.
- Rule evaluation.
- Valid skill pathway generation.
- Successful application startup.

## 8. Installation and Execution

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

