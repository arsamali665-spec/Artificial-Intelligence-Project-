# FLOW.md
## Runtime Flow and Module Interaction

This document describes the workflow implemented in the current Python files. It focuses on the movement of data through the application rather than repeating the project overview or design rationale.

## 1. Runtime architecture

The Streamlit application is the coordinator. It collects the student's answers, converts them into the field names expected by the AI modules, calls the relevant functions, and displays their results.

```mermaid
flowchart TD
    Student[Student] --> UI[app.py - Streamlit interface]
    UI -->|load at startup| KB[knowledge_base.py]
    KB --> Files[(JSON files in data/)]
    Files --> KB
    KB -->|records and validation| UI

    UI -->|profile + request| RE[recommendation_engine.py]
    RE -->|loads careers.json| KB
    RE --> Ranked[Ranked career records]

    Ranked -->|ranked candidates + constraints| CSP[constraints.py]
    CSP --> Shortlist[Selected shortlist]

    UI -->|career record + profile| Rules[career_rules.py]
    Rules --> Explanation[Rule results and explanations]

    UI -->|career ID + current skill IDs| Path[pathway_search.py]
    Path -->|loads careers and skills| KB
    Path --> Roadmap[A* learning sequence]

    UI -->|skill ID + career field| Resources[Learning-resource filter]
    Resources --> ResourceList[Relevant resource links]

    Shortlist --> UI
    Explanation --> UI
    Roadmap --> UI
    ResourceList --> UI
```

**Important:** The knowledge-base module reads JSON data; it does not perform recommendations. The recommendation, constraint, rule and pathway modules have separate responsibilities. The Streamlit file decides when to call them.

## 2. Startup and data loading

When `app.py` starts:

1. Streamlit page configuration is set.
2. `get_project_data()` is called. It is decorated with `st.cache_data`, so Streamlit can cache the returned data.
3. The function calls these knowledge-base loaders:
   - `load_careers()`
   - `load_skills()`
   - `load_subjects()`
   - `load_qualification_pathways()`
   - `load_learning_resources()`
   - `validate_knowledge_base()`
4. The knowledge base reads the corresponding JSON files from the project's `data/` directory.
5. `validate_knowledge_base()` also loads `sources.json` and checks whether career skill IDs and subject names refer to records that exist.
6. If loading raises an exception, the app displays an error and stops. Otherwise, it creates lookup dictionaries and assessment option lists from the loaded records.

The knowledge-base module supports either a JSON list or a dictionary containing a list under an accepted key. Invalid JSON, missing files or an unexpected data structure raise an error.

## 3. Assessment: from answers to an AI profile

The assessment is presented in three stages:

| Stage | Information collected |
|---|---|
| Education | Education level, country scope and subjects |
| Current skills | Skills the student already has |
| Interests | Topics or activities the student likes |

The answers are stored in Streamlit session state. The final assessment is saved in `ss.assessment` when the student selects **See my matches**.

The `current_profile()` function converts the saved answers into the format used by the AI modules:

```python
{
    "education_level": "...",
    "country_scope": "...",
    "subjects": ["..."],
    "skills": ["skill_id", "..."],
    "interests": ["..."],
    "work_styles": []
}
```

Skill names selected in the interface are converted into skill IDs using `SKILL_NAME_TO_ID`. The current implementation supplies an empty list for `work_styles`, because the current career dataset does not have populated work-style values.

```mermaid
flowchart TD
    A[Assessment answers] --> B[Save in Streamlit session state]
    B --> C[current_profile()]
    C --> D[Convert selected skill names to IDs]
    D --> E[Build profile dictionary]
    E --> F[Pass profile to relevant AI function]
```

## 4. Career ranking and CSP shortlisting

The recommendation and CSP stages run in sequence on the **Career Recommendations** page.

### Stage A — Weighted recommendation

`get_ranked_careers()` in `app.py` calls:

```python
recommend_careers(profile, top_n=len(CAREERS))
```

The recommendation engine loads the career records and calculates five category scores for each career:

| Category | Weight |
|---|---:|
| Skills | 35% |
| Interests | 30% |
| Subjects | 20% |
| Education | 10% |
| Work style | 5% |

For each category, the engine measures the overlap between the student's values and the career's values. A category with no student input or no career data receives zero for that category. The weighted category scores are combined into `match_score`.

Each result also contains a score breakdown, matched skills, missing skills, matched interests, matched subjects and a guidance-only explanation. Results are sorted by match score and then by matched-skill count.

### Stage B — CSP shortlist

The app passes the ranked results to `solve_career_csp()`.

On the recommendations page, the user can set:
- fields to exclude;
- maximum careers from one field (`0` means no limit);
- minimum match score;
- requested shortlist size.

The CSP first filters individual careers. It then uses backtracking to build a shortlist while preventing duplicate careers and enforcing the per-field limit. It checks required fields if any are supplied. The current recommendations-page UI does not expose a required-fields control, so it does not supply that constraint.

If a full shortlist cannot be formed, the CSP returns a partial shortlist where possible, along with a status and explanation.

```mermaid
flowchart TD
    A[Student profile] --> B[recommend_careers]
    B --> C[Calculate category overlaps]
    C --> D[Apply weighted total]
    D --> E[Sort all career results]
    E --> F[Ranked candidates]
    F --> G[Apply individual CSP filters]
    G --> H[Backtracking shortlist search]
    H --> I{Full valid shortlist?}
    I -->|Yes| J[Return satisfied shortlist]
    I -->|No| K[Return partial shortlist or no solution]
    J --> L[Display results]
    K --> L
```

The dashboard uses ranked recommendations directly; it does not run the CSP shortlist there.

## 5. Rule-based evaluation

`evaluate_career_rules(career, profile)` evaluates one career against one student profile. It is not the ranking algorithm and does not select the shortlist.

The function checks five conditions:

1. Whether at least one subject matches.
2. Whether at least one required skill is already held.
3. Whether at least one interest matches.
4. Whether the student's education level appears in the career's listed education pathways.
5. Whether the career is marked as a regulated profession.

It counts matches across subjects, skills and interests to produce one overall result:
- `good_initial_alignment` when at least two of those categories match;
- `some_initial_alignment` when one category matches;
- `limited_evidence` when none match.

The app displays this evaluation for the best-ranked career on the dashboard and for careers in the comparison view. It also displays the limitations and a warning when the career is marked as regulated.

## 6. Skills analysis

The Skills Analysis page lets the student select a target career. The app reads that career's `required_skills` and compares them with the skill IDs in the student's profile.

It displays each required skill as either **Already selected** or **Needs development**. The chart uses 100 or 0 to show this selected/not-selected status. It does not measure actual proficiency or certify that the student can perform the skill.

## 7. A* career roadmap

The Career Roadmap page initially places the student's highest-ranked careers near the top of the career selector, but the student can select another career from the knowledge base.

The app calls `plan_career_pathway(career_id, current_skills)`. That function loads careers and skills, finds the target career, and passes the career's required skill IDs to `astar_skill_pathway()`.

A* treats a state as the set of skills already acquired:
- **Start state:** the student's current skill IDs.
- **Goal:** all target skills and all their prerequisites have been acquired.
- **Action:** add one missing skill whose prerequisites are already in the state.
- **Step cost:** 1 for each added skill.
- **Heuristic:** number of skills still missing from the target career's prerequisite closure.

The planner returns an ordered sequence of learning steps, the total number of steps and the number of states explored. It can also return `already_complete` or `no_path`.

```mermaid
flowchart TD
    A[Choose target career] --> B[Load career and skill records]
    B --> C[Read required skill IDs]
    C --> D[Find all prerequisite skills]
    D --> E[Set current skills as start state]
    E --> F[Run A* search]
    F --> G{All target skills acquired?}
    G -->|No| H[Add an eligible skill whose prerequisites are met]
    H --> F
    G -->|Yes| I[Reconstruct ordered learning steps]
    I --> J[Display roadmap]
```

The A* implementation considers only skills in the selected career's required-skill prerequisite closure. Each learning action has equal cost. A missing or cyclic prerequisite relationship can prevent a valid path from being found.

## 8. Learning resources and qualification guidance

After a successful A* pathway is displayed, the app looks for learning resources for each recommended skill step.

A resource is included when:
- its `skill_ids` contains the step's skill ID; and
- its `career_fields` contains the selected career's field, or contains `All fields`.

Resource IDs are tracked so the same resource is not displayed repeatedly.

Separately, the app chooses a general qualification-pathway record using the student's country scope and education level. The expected IDs are:
- `PK_INTERMEDIATE` or `PK_UNIVERSITY` for Pakistan;
- `INTL_INTERMEDIATE` or `INTL_UNIVERSITY` for International.

If a matching record exists, its description and verification requirements are displayed. This is general guidance, not an admission or licensing decision.

## 9. Page-to-function map

| Streamlit page | Main processing |
|---|---|
| Welcome | Explains the application and starts the assessment |
| Dashboard | Uses weighted ranking; shows evidence and rule evaluation for the best match |
| Career Assessment | Collects and stores student answers |
| Career Recommendations | Runs weighted ranking followed by CSP shortlisting; supports comparison and rule explanations |
| Skills Analysis | Compares selected skills with a career's required skills |
| Career Roadmap | Runs A* and filters learning resources; displays a general qualification pathway |
| User Profile | Saves a display name in session state and shows assessment details |

## 10. Data files read by the current implementation

| JSON file | Used for |
|---|---|
| `careers.json` | Career records, fields, interests, subjects, required skills and education pathways |
| `skills.json` | Skill records and prerequisite relationships |
| `subjects.json` | Assessment subject options and validation of career subject references |
| `qualification_pathways.json` | General qualification guidance |
| `learning_resources.json` | Resources matched to roadmap skill steps and career fields |
| `sources.json` | Source records loaded during knowledge-base validation |

## 11. Implementation notes and boundaries

- The app loads and validates the project data at startup. The recommendation engine and pathway planner also call knowledge-base loaders when they run.
- The recommendation score is a profile-overlap score. It is not a prediction of career success or official admission eligibility.
- Education contributes to the weighted score as a soft signal. The rule engine also reports whether the education level is listed in the dataset, but does not make an official eligibility decision.
- The current profile builder sets `work_styles` to an empty list. Therefore, the work-style category contributes no matching points in the current application flow.
- The recommendations page exposes excluded fields, maximum per field, minimum score and shortlist size. Other CSP constraints are supported by the module but are not currently exposed in that page's controls.
- The profile settings for roadmap reminders and profile sharing are visual toggles only; the current code does not connect them to email or sharing services. 
