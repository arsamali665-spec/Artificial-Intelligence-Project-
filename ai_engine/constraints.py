"""
Constraint Satisfaction Problem (CSP) for career shortlisting.

The recommendation engine ranks careers. This module then selects a shortlist
that satisfies the student's explicit constraints.

CSP variables:
    Each shortlist position is a variable.

Domains:
    Careers that pass the student's individual filters.

Constraints:
    - A career cannot appear twice.
    - A field can appear only up to max_per_field times.
    - Required fields must be represented when possible.
    - Every selected career must meet the minimum match score.

This module does not treat indicative subjects as official admission rules.
"""

from collections import Counter


def _normalise(value):
    """Convert a string or collection of strings into lowercase values."""
    if value is None:
        return set()

    if isinstance(value, str):
        value = [value]

    return {
        str(item).strip().lower()
        for item in value
        if str(item).strip()
    }


def _passes_individual_constraints(career, constraints):
    """Check constraints that apply to one career independently."""
    career_id = str(career.get("career_id", "")).lower()
    career_name = str(career.get("career_name", "")).lower()
    field = str(career.get("field", "")).lower()
    score = float(career.get("match_score", 0))

    allowed_fields = _normalise(constraints.get("allowed_fields"))
    excluded_fields = _normalise(constraints.get("excluded_fields"))
    excluded_careers = _normalise(constraints.get("excluded_careers"))
    minimum_score = float(constraints.get("minimum_score", 0))

    if allowed_fields and field not in allowed_fields:
        return False

    if field in excluded_fields:
        return False

    if career_id in excluded_careers or career_name in excluded_careers:
        return False

    if score < minimum_score:
        return False

    return True


def _can_add(career, selected, constraints):
    """Check shortlist-wide constraints before adding a career."""
    selected_ids = {
        str(item.get("career_id", "")).lower()
        for item in selected
    }

    career_id = str(career.get("career_id", "")).lower()
    if career_id in selected_ids:
        return False

    max_per_field = int(constraints.get("max_per_field", 0))
    if max_per_field > 0:
        field = career.get("field", "")
        field_counts = Counter(
            item.get("field", "") for item in selected
        )
        if field_counts[field] >= max_per_field:
            return False

    return True


def _required_fields_satisfied(selected, required_fields):
    """Return True when every required field is represented."""
    selected_fields = {
        str(item.get("field", "")).lower()
        for item in selected
    }
    return required_fields.issubset(selected_fields)


def solve_career_csp(candidates, constraints=None, shortlist_size=5):
    """
    Use backtracking search to build a shortlist satisfying the constraints.

    Parameters:
        candidates: ranked career dictionaries from recommend_careers().
        constraints: optional dictionary, for example:
            {
                "allowed_fields": ["Information Technology", "Engineering"],
                "excluded_fields": ["Medical and Healthcare"],
                "excluded_careers": ["C012", "Graphic Designer"],
                "minimum_score": 10,
                "max_per_field": 2,
                "required_fields": ["Engineering"]
            }
        shortlist_size: maximum number of careers to return.

    Returns:
        A dictionary with selected careers, status, and explanation.
    """
    if not isinstance(candidates, list):
        raise TypeError("candidates must be a list.")

    if not isinstance(constraints, dict):
        if constraints is None:
            constraints = {}
        else:
            raise TypeError("constraints must be a dictionary.")

    if not isinstance(shortlist_size, int) or shortlist_size < 1:
        raise ValueError("shortlist_size must be a positive integer.")

    required_fields = _normalise(constraints.get("required_fields"))
    max_per_field = constraints.get("max_per_field", 0)
    if not isinstance(max_per_field, int) or max_per_field < 0:
        raise ValueError("max_per_field must be zero or a positive integer.")

    domains = [
        career for career in candidates
        if _passes_individual_constraints(career, constraints)
    ]

    # Keep the original ranking order so the highest-ranked valid options
    # are considered first by the backtracking search.
    selected = []
    solutions = []

    def backtrack(start_index):
        if len(selected) == shortlist_size:
            if _required_fields_satisfied(selected, required_fields):
                solutions.append(selected.copy())
                return True
            return False

        # Stop if there are not enough remaining candidates.
        remaining_slots = shortlist_size - len(selected)
        if len(domains) - start_index < remaining_slots:
            return False

        for index in range(start_index, len(domains)):
            career = domains[index]

            if not _can_add(career, selected, constraints):
                continue

            selected.append(career)

            if backtrack(index + 1):
                return True

            selected.pop()

        return False

    found_full_solution = backtrack(0)

    if found_full_solution:
        chosen = solutions[0]
        status = "satisfied"
        message = "A shortlist satisfying all supplied constraints was found."
    else:
        # If the requested full shortlist is impossible, return the best
        # partial set that still respects all individual and shortlist rules.
        chosen = []
        for career in domains:
            if len(chosen) >= shortlist_size:
                break
            if _can_add(career, chosen, constraints):
                chosen.append(career)

        status = "partial" if chosen else "no_solution"
        message = (
            "No full shortlist satisfied all constraints. "
            "A partial shortlist is shown where possible. "
            "Check required fields or relax the constraints."
        )

    return {
        "status": status,
        "message": message,
        "selected_careers": chosen,
        "requested_shortlist_size": shortlist_size,
        "returned_count": len(chosen),
        "candidate_count_after_individual_filters": len(domains),
        "required_fields_satisfied": _required_fields_satisfied(
            chosen, required_fields
        ),
    }


if __name__ == "__main__":
    # Small example to demonstrate the CSP without loading the full app.
    sample_candidates = [
        {
            "career_id": "C01",
            "career_name": "Software Developer",
            "field": "Information Technology",
            "match_score": 85,
        },
        {
            "career_id": "C02",
            "career_name": "Data Analyst",
            "field": "Information Technology",
            "match_score": 80,
        },
        {
            "career_id": "C03",
            "career_name": "Civil Engineer",
            "field": "Engineering",
            "match_score": 78,
        },
        {
            "career_id": "C04",
            "career_name": "Graphic Designer",
            "field": "Arts and Creative Design",
            "match_score": 74,
        },
    ]

    sample_constraints = {
        "excluded_fields": ["Arts and Creative Design"],
        "max_per_field": 1,
        "required_fields": ["Engineering"],
    }

    result = solve_career_csp(
        sample_candidates,
        constraints=sample_constraints,
        shortlist_size=2,
    )

    print("CSP Career Shortlist")
    print("--------------------")
    print("Status:", result["status"])
    print(result["message"])

    for career in result["selected_careers"]:
        print(
            f"- {career['career_name']} "
            f"({career['field']}) - {career['match_score']}%"
        )
