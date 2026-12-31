# TESTING.md

# Testing and Verification Record

**Project:** AI-Powered Career Guidance and Personalized Pathway Recommendation System  
**Course:** Introduction to Artificial Intelligence  
**Institution:** University of Management and Technology (UMT)

## Team and Responsibilities

| Team member | Project responsibility |
|---|---|
| Muhammad Arsam Arif | Frontend development and Streamlit interface |
| Shehryar | AI algorithm development |
| Meekal | Project documentation |

## Testing Overview

The team reports that the application was tested and no errors were encountered during testing. The checks below summarize the main areas reviewed in the application.

## Test Results

| ID | Area tested | Verification | Result |
|---|---|---|---|
| T01 | Application startup | Application launches and opens in the browser. | Passed |
| T02 | Knowledge-base loading | Application loads the career, skill, subject, qualification pathway, learning resource, and source data. | Passed |
| T03 | Assessment flow | Education, country scope, subjects, skills, and interests can be selected through the assessment. | Passed |
| T04 | Profile handling | Assessment selections are used to form the user profile for recommendations. | Passed |
| T05 | Weighted career matching | Career recommendations are generated using the implemented matching weights: skills 35%, interests 30%, subjects 20%, education 10%, and work style 5%. | Passed |
| T06 | Recommendation ranking | Career results are ordered by the recommendation score and the engine's tie-breaking logic. | Passed |
| T07 | Constraint-based shortlist | Shortlist generation applies the available constraints, including excluded fields, minimum score, and maximum careers per field. | Passed |
| T08 | Career explanation rules | Rule-based explanations evaluate subject match, required skills, interest match, education pathway, and regulated-profession status. | Passed |
| T09 | Skills analysis | The skills page compares the user's selected skills with the skills required by a selected career. | Passed |
| T10 | A* career roadmap | The roadmap search generates a skill-development sequence while respecting skill prerequisites. | Passed |
| T11 | Learning resources | Relevant learning resources are displayed using the available skill and career-field information. | Passed |
| T12 | Qualification pathways | The application displays the available qualification pathway for the selected country scope and education level. | Passed |
| T13 | Page navigation | The sidebar navigation opens the available application pages. | Passed |
| T14 | Session navigation | Profile and assessment information remains available during normal navigation within the application. | Passed |
| T15 | Interface display | Main interface sections, controls, and result components display without reported errors. | Passed |

## Testing Summary

| Result | Total |
|---|---:|
| Passed | 15 |
| Failed | 0 |
| Errors reported | 0 |

## Issues Found

No errors were reported by the team during testing.

## Team Contribution to Testing

- **Muhammad Arsam Arif** contributed the frontend implementation and checked the user-facing application flow and interface.
- **Shehryar** developed the AI algorithms used for career matching, constraint-based selection, rule explanations, and pathway search.
- **Meekal** prepared the project documentation, including this testing record.

## Conclusion of Testing

The team reports that the application completed its testing without errors. The tested areas covered application use, data loading, assessment, career recommendations, AI functionality, roadmap generation, and navigation.

