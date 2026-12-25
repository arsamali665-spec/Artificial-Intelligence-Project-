"""
Career recommendation engine.

Ranks careers by comparing a student's profile with the career knowledge base.
This is a transparent matching score, not a prediction of guaranteed career success
or official admission eligibility.
"""

from ai_engine.knowledge_base import load_careers


def _normalise_list(values):
    """Convert a profile value into a clean, lowercase set of strings."""
    if values is None:
        return set()

    if isinstance(values, str):
        values = [values]

    return {
        str(value).strip().lower()
        for value in values
        if str(value).strip()
    }


def _overlap(profile_values, career_values):
    """Return the values that appear in both lists, ignoring letter case."""
    profile_set = _normalise_list(profile_values)
    career_set = _normalise_list(career_values)
    return sorted(profile_set.intersection(career_set))


def _score_match(profile_values, career_values):
    """
    Calculate a percentage match for one category.

    A category with no career data or no student input contributes zero.
    """
    profile_set = _normalise_list(profile_values)
    career_set = _normalise_list(career_values)

    if not profile_set or not career_set:
        return 0.0

    return (len(profile_set.intersection(career_set)) / len(profile_set)) * 100


def _get_profile_value(profile, *possible_names):
    """Read a profile field while allowing a few common field-name variants."""
    for name in possible_names:
        if name in profile:
            return profile[name]
    return []


def recommend_careers(profile, top_n=5):
    """
    Return the top matching careers for a student profile.

    Expected profile example:
    {
        "education_level": "Intermediate",
        "subjects": ["Mathematics", "Physics"],
        "skills": ["problem_solving", "programming"],
        "interests": ["technology", "solving problems"],
        "work_styles": ["independent work"]
    }

    The function accepts missing profile fields. Missing information simply
    receives no points; it does not count as a mismatch.
    """
    if not isinstance(profile, dict):
        raise TypeError("profile must be a dictionary.")

    if not isinstance(top_n, int) or top_n < 1:
        raise ValueError("top_n must be a positive integer.")

    careers = load_careers()

    student_education = _get_profile_value(
        profile, "education_level", "education"
    )
    student_subjects = _get_profile_value(
        profile, "subjects", "completed_subjects"
    )
    student_skills = _get_profile_value(
        profile, "skills", "current_skills"
    )
    student_interests = _get_profile_value(
        profile, "interests"
    )
    student_work_styles = _get_profile_value(
        profile, "work_styles", "preferred_work_styles"
    )

    # The weights add up to 100. Education is a soft matching signal here;
    # official admission requirements are checked separately.
    weights = {
        "skills": 35,
        "interests": 30,
        "subjects": 20,
        "education": 10,
        "work_style": 5,
    }

    results = []

    for career in careers:
        career_skills = career.get("required_skills", [])
        career_interests = career.get("interests", [])
        career_subjects = career.get("subjects", [])
        career_education = career.get("education_levels", [])
        career_work_styles = career.get("work_styles", [])

        skill_score = _score_match(student_skills, career_skills)
        interest_score = _score_match(student_interests, career_interests)
        subject_score = _score_match(student_subjects, career_subjects)
        education_score = _score_match(
            student_education, career_education
        )
        work_style_score = _score_match(
            student_work_styles, career_work_styles
        )

        breakdown = {
            "skills": round(skill_score, 2),
            "interests": round(interest_score, 2),
            "subjects": round(subject_score, 2),
            "education": round(education_score, 2),
            "work_style": round(work_style_score, 2),
        }

        total_score = sum(
            breakdown[category] * weight / 100
            for category, weight in weights.items()
        )

        matched_skills = _overlap(student_skills, career_skills)
        missing_skills = sorted(
            _normalise_list(career_skills) - _normalise_list(student_skills)
        )

        results.append({
            "career_id": career.get("id"),
            "career_name": career.get("name", "Unnamed career"),
            "field": career.get("field", "Uncategorised"),
            "description": career.get("description", ""),
            "match_score": round(total_score, 2),
            "score_breakdown": breakdown,
            "matched_skills": matched_skills,
            "skills_to_develop": missing_skills,
            "matched_interests": _overlap(
                student_interests, career_interests
            ),
            "matched_subjects": _overlap(
                student_subjects, career_subjects
            ),
            "regulated_profession": career.get(
                "regulated_profession", False
            ),
            "qualification_note": career.get("qualification_note", ""),
            "explanation": (
                "The score is based on profile overlap. It is a guidance "
                "signal only and does not confirm admission or professional eligibility."
            ),
        })

    results.sort(
        key=lambda item: (
            item["match_score"],
            len(item["matched_skills"]),
            item["career_name"].lower(),
        ),
        reverse=True,
    )

    return results[:top_n]


if __name__ == "__main__":
    sample_profile = {
        "education_level": "Intermediate",
        "subjects": ["Mathematics", "Physics", "Computer Science"],
        "skills": ["problem_solving", "programming"],
        "interests": ["technology", "solving problems"],
        "work_styles": [],
    }

    recommendations = recommend_careers(sample_profile, top_n=5)

    print("Sample Career Recommendations")
    print("------------------------------")

    for number, career in enumerate(recommendations, start=1):
        print(
            f"{number}. {career['career_name']} "
            f"({career['field']}) - {career['match_score']}%"
        )
        print("   Matched skills:", career["matched_skills"])
        print("   Skills to develop:", career["skills_to_develop"])
