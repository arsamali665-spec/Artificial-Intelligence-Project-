"""
Loads and validates the project's JSON knowledge base.

This module does not make career recommendations. It provides clean data
to the recommendation, constraint, rules, and pathway-search modules.
"""

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def _read_json(filename):
    """Read one JSON file from the project's data folder."""
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing data file: {file_path}. "
            "Make sure the file exists inside the data folder."
        )

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"{filename} contains invalid JSON: {error}"
        ) from error


def _get_records(data, possible_keys):
    """
    Support either a plain JSON list or a dictionary containing a list.

    This makes the loader tolerant of both common JSON layouts.
    """
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in possible_keys:
            value = data.get(key)
            if isinstance(value, list):
                return value

    raise ValueError(
        f"Expected a JSON list or a dictionary containing one of: "
        f"{', '.join(possible_keys)}"
    )


def load_careers():
    """Return all career records."""
    data = _read_json("careers.json")
    return _get_records(data, ["careers", "occupations", "data"])


def load_skills():
    """Return all skill records."""
    data = _read_json("skills.json")
    return _get_records(data, ["skills", "data"])


def load_subjects():
    """Return all subject records."""
    data = _read_json("subjects.json")
    return _get_records(data, ["subjects", "data"])


def load_qualification_pathways():
    """Return the education pathway records."""
    data = _read_json("qualification_pathways.json")
    return _get_records(data, ["pathways", "qualification_pathways", "data"])


def load_learning_resources():
    """Return all learning resource records."""
    data = _read_json("learning_resources.json")
    return _get_records(data, ["resources", "learning_resources", "data"])


def load_sources():
    """Return the project's source/reference records."""
    data = _read_json("sources.json")
    return _get_records(data, ["sources", "data"])


def validate_knowledge_base():
    """
    Check that the main data files load and that career skill/subject
    references point to records that exist.

    Returns a dictionary containing counts and any validation errors.
    """
    careers = load_careers()
    skills = load_skills()
    subjects = load_subjects()
    pathways = load_qualification_pathways()
    resources = load_learning_resources()
    sources = load_sources()

    errors = []

    skill_ids = {
        item.get("id")
        for item in skills
        if isinstance(item, dict) and item.get("id")
    }
    subject_names = {
        item.get("name")
        for item in subjects
        if isinstance(item, dict) and item.get("name")
    }

    for career in careers:
        if not isinstance(career, dict):
            errors.append("A career record is not a JSON object.")
            continue

        career_name = career.get("name", career.get("id", "Unknown career"))

        for skill_id in career.get("required_skills", []):
            if skill_id not in skill_ids:
                errors.append(
                    f"{career_name}: skill '{skill_id}' has no definition."
                )

        for subject_name in career.get("subjects", []):
            if subject_name not in subject_names:
                errors.append(
                    f"{career_name}: subject '{subject_name}' has no definition."
                )

    return {
        "counts": {
            "careers": len(careers),
            "skills": len(skills),
            "subjects": len(subjects),
            "qualification_pathways": len(pathways),
            "learning_resources": len(resources),
            "sources": len(sources),
        },
        "errors": errors,
        "valid": len(errors) == 0,
    }


if __name__ == "__main__":
    result = validate_knowledge_base()

    print("Knowledge Base Check")
    print("--------------------")

    for name, count in result["counts"].items():
        print(f"{name.replace('_', ' ').title()}: {count}")

    if result["valid"]:
        print("\nAll career skill and subject references are valid.")
    else:
        print(f"\nFound {len(result['errors'])} problem(s):")
        for error in result["errors"]:
            print("-", error)
