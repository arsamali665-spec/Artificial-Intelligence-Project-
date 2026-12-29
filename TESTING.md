# TESTING.md

# Test Plan and Test Record

**Project:** AI-Powered Career Guidance and Personalized Pathway Recommendation System  
**Course:** Introduction to Artificial Intelligence  
**Team:** Muhammad Arsam Arif (frontend), Shehryar (AI algorithms), and Meekal (documentation)

This document defines checks for the current application. A test is not considered passed until a team member runs it and records the observed result.

## 1. Test Environment

Record the environment used for each test run.

| Item | Details |
|---|---|
| Operating system | [Enter OS and version] |
| Python version | [Enter version] |
| Streamlit version | [Enter installed version] |
| Plotly version | [Enter installed version] |
| Test date | [Enter date] |
| Tested by | Record the name of the person who actually ran the tests. |

## 2. Application Startup and Data Loading

| ID | Test | Procedure | Expected result | Actual result / status |
|---|---|---|---|---|
| T01 | Install dependencies | Run `python -m pip install -r requirements.txt`. | Required packages install without an error. | [Not run] |
| T02 | Start application | Run `python -m streamlit run app.py`. | Streamlit starts and the application opens in a browser. | [Not run] |
| T03 | Load knowledge base | Open the application and allow its data-loading function to run. | Required JSON datasets load and validation completes without an application error. | [Not run] |
| T04 | Missing or invalid data | In a separate test copy, temporarily make a required JSON file unavailable or invalid, then start the app. | Record the actual error handling. Do not modify the submission data during this test. | [Not run] |

## 3. User Assessment and Profile

| ID | Test | Procedure | Expected result | Actual result / status |
|---|---|---|---|---|
| T05 | Education details | Complete the education stage using valid selections. | The selected education level, country scope, and subjects are retained for the assessment. | [Not run] |
| T06 | Skills selection | Select several available skills and continue. | Selected skill IDs are included in the profile used by the recommendation process. | [Not run] |
| T07 | Interests selection | Select interests and complete the assessment. | Selected interests are included in the profile. | [Not run] |
| T08 | Profile display | Open the profile page after completing an assessment. | The page displays the available profile information consistently with the selections made. | [Not run] |

## 4. AI Recommendation and Constraint Checks

| ID | Test | Procedure | Expected result | Actual result / status |
|---|---|---|---|---|
| T09 | Weighted matching | Submit a profile containing selected skills, interests, and subjects. | Career results are produced with matching scores based on the implemented weights: skills 35%, interests 30%, subjects 20%, education 10%, and work style 5%. | [Not run] |
| T10 | Ranking order | Review the returned career list. | Results are ordered by the recommendation engine's score and tie-breaking logic. | [Not run] |
| T11 | Excluded fields | Exclude a field in the shortlist controls and generate the shortlist. | Careers from the excluded field do not appear in the shortlist. | [Not run] |
| T12 | Minimum score | Set a minimum score and generate the shortlist. | Careers below the selected threshold are filtered out. | [Not run] |
| T13 | Maximum per field | Set a limit for careers from each field. | The shortlist respects the configured field limit when enough eligible candidates exist. | [Not run] |
| T14 | Limited candidate pool | Use restrictive shortlist settings. | If a complete shortlist cannot be formed, record whether the system returns a partial result or no result. | [Not run] |

## 5. Explainability and Skill Analysis

| ID | Test | Procedure | Expected result | Actual result / status |
|---|---|---|---|---|
| T15 | Career rules | Open a recommended career's rule explanation. | The explanation reflects the implemented checks for subject match, required skills, interest match, education pathway, and regulated-profession status. | [Not run] |
| T16 | Skills comparison | Open Skills Analysis for a selected career. | Required skills are identified as already selected or needing development according to the profile's selected skill IDs. | [Not run] |
| T17 | No matching profile items | Test a profile with no overlap for a category. | The relevant category is treated as having no match; record the displayed result. | [Not run] |

## 6. Career Roadmap and Learning Resources

| ID | Test | Procedure | Expected result | Actual result / status |
|---|---|---|---|---|
| T18 | A* roadmap | Select a career and open its roadmap. | The pathway search returns a sequence of missing skills that respects the defined prerequisite relationships. | [Not run] |
| T19 | Existing skills | Select some skills that are required by the target career, then generate the roadmap. | Skills already in the profile are treated as acquired and are not needlessly added again. | [Not run] |
| T20 | Learning resources | Review resources associated with a roadmap skill or career field. | Displayed resources match the available resource data and the implemented filters. | [Not run] |
| T21 | Qualification pathway | Test a supported combination of country scope and education level. | The application selects the corresponding available qualification pathway data. | [Not run] |

## 7. Interface and Navigation

| ID | Test | Procedure | Expected result | Actual result / status |
|---|---|---|---|---|
| T22 | Page navigation | Visit each available page using the sidebar. | Each page opens without breaking the application. | [Not run] |
| T23 | Session navigation | Move between assessment and result pages. | Relevant session information remains available during normal navigation. | [Not run] |
| T24 | Screen layout | Review the interface at the screen sizes used for the demonstration. | Text, controls, and result sections remain readable and usable. | [Not run] |

## 8. Test Execution Summary

Complete this section after running the tests.

| Result | Count |
|---|---:|
| Passed | [Enter count] |
| Failed | [Enter count] |
| Blocked | [Enter count] |
| Not run | [Enter count] |

### Defects or unexpected behavior

| Test ID | Observed issue | Steps to reproduce | Action taken |
|---|---|---|---|
| [ID] | [Describe the actual issue] | [Steps] | [Fix or planned action] |

### Evidence

Add links or references to genuine screenshots, terminal output, test logs, or demonstration recordings. Do not mark a test as passed based only on its expected result.

- Evidence 1: [Add file or screenshot reference]
- Evidence 2: [Add file or screenshot reference]
- Evidence 3: [Add file or screenshot reference]

---

**Important:** This is a test plan, not proof that the tests have passed. Run the checks on the actual project and update each status with the observed outcome before submission.
