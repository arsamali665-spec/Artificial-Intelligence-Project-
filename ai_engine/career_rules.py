"""
Rule-based career reasoning using simple IF-THEN logic.

This module provides explainable rules alongside the recommendation scores.
It does not make official admission, licensing, or employment decisions.
"""


def _as_set(value):
    """Convert a string or list of strings into a lowercase set."""
    if value is None:
        return set()
    if isinstance(value, str):
        value = [value]
    return {
        str(item).strip().lower()
        for item in value
        if str(item).strip()
    }


def evaluate_career_rules(career, profile):
    """
    Evaluate a career against a student profile using explicit rules.

    Expected career fields include:
        name, field, subjects, required_skills, interests,
        education_levels, regulated_profession, qualification_note

    Expected profile fields may include:
        education_level, subjects, skills, interests

    Returns:
        A dictionary containing matched facts, rule results, and explanation.
    """
    if not isinstance(career, dict):
        raise TypeError("career must be a dictionary.")
    if not isinstance(profile, dict):
        raise TypeError("profile must be a dictionary.")

    student_subjects = _as_set(profile.get("subjects"))
    student_skills = _as_set(profile.get("skills"))
    student_interests = _as_set(profile.get("interests"))
    student_education = str(
        profile.get("education_level", "")
    ).strip().lower()

    career_subjects = _as_set(career.get("subjects"))
    career_skills = _as_set(career.get("required_skills"))
    career_interests = _as_set(career.get("interests"))
    career_education = _as_set(career.get("education_levels"))

    matched_subjects = sorted(student_subjects & career_subjects)
    matched_skills = sorted(student_skills & career_skills)
    matched_interests = sorted(student_interests & career_interests)

    missing_skills = sorted(career_skills - student_skills)

    rules = []

    # Rule 1: Subject alignment.
    if matched_subjects:
        rules.append({
            "rule": "IF at least one student subject matches a career subject",
            "result": "matched",
            "explanation": (
                "The student's subjects have some alignment with this career."
            ),
        })
    else:
        rules.append({
            "rule": "IF at least one student subject matches a career subject",
            "result": "not_matched",
            "explanation": (
                "No direct subject match was found in the available data."
            ),
        })

    # Rule 2: Existing skills.
    if matched_skills:
        rules.append({
            "rule": "IF the student has one or more required career skills",
            "result": "matched",
            "explanation": (
                "The student already has some skills listed for this career."
            ),
        })
    else:
        rules.append({
            "rule": "IF the student has one or more required career skills",
            "result": "not_matched",
            "explanation": (
                "No required skills were matched; the listed skills may need "
                "to be developed."
            ),
        })

    # Rule 3: Interest alignment.
    if matched_interests:
        rules.append({
            "rule": "IF student interests overlap with career interests",
            "result": "matched",
            "explanation": "The career aligns with at least one stated interest.",
        })
    else:
        rules.append({
            "rule": "IF student interests overlap with career interests",
            "result": "not_matched",
            "explanation": "No direct interest match was found in the available data.",
        })

    # Rule 4: Education information is an indicative pathway, not a guarantee.
    if student_education and student_education in career_education:
        rules.append({
            "rule": "IF the student's education level appears in the career pathway",
            "result": "pathway_listed",
            "explanation": (
                "This education level is listed as a possible pathway in the "
                "project dataset. Check the relevant institution's requirements."
            ),
        })
    else:
        rules.append({
            "rule": "IF the student's education level appears in the career pathway",
            "result": "not_confirmed",
            "explanation": (
                "The dataset does not confirm this education level as a pathway. "
                "This is not an official eligibility decision."
            ),
        })

    # Rule 5: Regulated-profession caution.
    is_regulated = bool(career.get("regulated_profession", False))
    if is_regulated:
        rules.append({
            "rule": "IF the career is marked as regulated",
            "result": "verification_required",
            "explanation": (
                "Verify current country-specific qualifications, accreditation, "
                "and licensing requirements with the relevant authority."
            ),
        })
    else:
        rules.append({
            "rule": "IF the career is marked as regulated",
            "result": "not_flagged",
            "explanation": (
                "This dataset does not flag the career for regulated-profession "
                "verification. Check local requirements where relevant."
            ),
        })

    matched_categories = sum([
        bool(matched_subjects),
        bool(matched_skills),
        bool(matched_interests),
    ])

    if matched_categories >= 2:
        overall = "good_initial_alignment"
        summary = (
            "The available profile matches this career in at least two areas: "
            "subjects, skills, or interests."
        )
    elif matched_categories == 1:
        overall = "some_initial_alignment"
        summary = (
            "The available profile matches this career in one area. "
            "More information may improve the assessment."
        )
    else:
        overall = "limited_evidence"
        summary = (
            "The available profile provides limited evidence of alignment "
            "with this career."
        )

    return {
        "career_name": career.get("name", career.get("career_name", "Unknown")),
        "field": career.get("field", ""),
        "overall_rule_result": overall,
        "summary": summary,
        "matched_subjects": matched_subjects,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "matched_interests": matched_interests,
        "regulated_profession": is_regulated,
        "rules": rules,
        "limitations": [
            "Results depend on the completeness and accuracy of the project data.",
            "A subject or education-pathway match is not an admission guarantee.",
            "Country-specific professional requirements must be checked separately.",
        ],
    }


if __name__ == "__main__":
    sample_career = {
        "name": "Software Developer",
        "field": "Information Technology",
        "subjects": ["Mathematics", "Computer Science"],
        "required_skills": ["programming", "problem_solving"],
        "interests": ["technology", "solving problems"],
        "education_levels": ["Intermediate", "University"],
        "regulated_profession": False,
    }

    sample_profile = {
        "education_level": "Intermediate",
        "subjects": ["Mathematics", "Physics"],
        "skills": ["problem_solving"],
        "interests": ["technology"],
    }

    result = evaluate_career_rules(sample_career, sample_profile)

    print("Rule-Based Career Evaluation")
    print("----------------------------")
    print("Career:", result["career_name"])
    print("Overall result:", result["overall_rule_result"])
    print(result["summary"])
    print("Matched subjects:", result["matched_subjects"])
    print("Matched skills:", result["matched_skills"])
    print("Matched interests:", result["matched_interests"])
    print("\nApplied rules:")
    for item in result["rules"]:
        print(f"- {item['result']}: {item['explanation']}")
