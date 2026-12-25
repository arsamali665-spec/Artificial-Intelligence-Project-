"""
A* skill pathway planner.

The planner treats each state as the set of skills a student has acquired.
An action adds one skill whose prerequisites have already been acquired.
The goal is to acquire all skills required by a target career.

Each learning step costs 1. The heuristic counts the remaining skills in
the target's prerequisite closure, so it never overestimates the number of
steps needed.
"""

import heapq
import itertools

from ai_engine.knowledge_base import load_careers, load_skills


def _normalise_ids(values):
    if values is None:
        return set()
    if isinstance(values, str):
        values = [values]
    return {
        str(value).strip()
        for value in values
        if str(value).strip()
    }


def _build_skill_map(skills):
    skill_map = {}
    for skill in skills:
        skill_id = skill.get("id")
        if not skill_id:
            raise ValueError("Every skill must have an 'id'.")
        if skill_id in skill_map:
            raise ValueError(f"Duplicate skill ID: {skill_id}")
        skill_map[skill_id] = skill
    return skill_map


def _get_prerequisites(skill):
    return _normalise_ids(skill.get("prerequisites", []))


def _required_skill_closure(target_skills, skill_map):
    """Return target skills plus every prerequisite needed to learn them."""
    closure = set()
    pending = list(target_skills)

    while pending:
        skill_id = pending.pop()

        if skill_id not in skill_map:
            raise ValueError(
                f"Career refers to unknown skill ID: {skill_id}"
            )

        if skill_id in closure:
            continue

        closure.add(skill_id)
        for prerequisite in _get_prerequisites(skill_map[skill_id]):
            if prerequisite not in skill_map:
                raise ValueError(
                    f"Skill '{skill_id}' has unknown prerequisite "
                    f"'{prerequisite}'."
                )
            pending.append(prerequisite)

    return closure


def _heuristic(learned, required_closure):
    """Admissible estimate: one unit-cost action for each missing skill."""
    return len(required_closure - learned)


def _reconstruct_path(came_from, final_state):
    path = []
    state = final_state

    while state in came_from:
        previous_state, learned_skill = came_from[state]
        path.append(learned_skill)
        state = previous_state

    path.reverse()
    return path


def astar_skill_pathway(skills, current_skills, target_skills):
    """
    Find a minimum-step learning sequence using A*.

    Args:
        skills: list of skill dictionaries from skills.json.
        current_skills: skill IDs the student already has.
        target_skills: skill IDs required by the career.

    Returns:
        Dictionary with status, ordered learning steps, and search metrics.
    """
    if not isinstance(skills, list):
        raise TypeError("skills must be a list.")

    skill_map = _build_skill_map(skills)
    current = _normalise_ids(current_skills)
    targets = _normalise_ids(target_skills)

    unknown_current = current - set(skill_map)
    if unknown_current:
        raise ValueError(
            f"Unknown current skill IDs: {sorted(unknown_current)}"
        )

    if not targets:
        return {
            "status": "already_complete",
            "message": "No target skills were provided.",
            "learning_steps": [],
            "total_steps": 0,
            "states_explored": 0,
        }

    required_closure = _required_skill_closure(targets, skill_map)
    missing = required_closure - current

    if not missing:
        return {
            "status": "already_complete",
            "message": "The student already has all target skills and prerequisites.",
            "learning_steps": [],
            "total_steps": 0,
            "states_explored": 0,
        }

    # A* priority queue entries: (f_score, tie_breaker, g_score, state).
    counter = itertools.count()
    start_state = frozenset(current)
    frontier = [
        (_heuristic(start_state, required_closure), next(counter), 0, start_state)
    ]

    best_cost = {start_state: 0}
    came_from = {}
    explored = 0
    final_state = None

    while frontier:
        _, _, cost_so_far, state = heapq.heappop(frontier)

        if cost_so_far != best_cost.get(state):
            continue

        explored += 1

        if required_closure.issubset(state):
            final_state = state
            break

        # Only skills needed for this career are considered.
        for skill_id in sorted(required_closure - set(state)):
            prerequisites = _get_prerequisites(skill_map[skill_id])

            # A skill can be learned only after all its prerequisites.
            if not prerequisites.issubset(state):
                continue

            next_state = frozenset(set(state) | {skill_id})
            new_cost = cost_so_far + 1

            if new_cost < best_cost.get(next_state, float("inf")):
                best_cost[next_state] = new_cost
                came_from[next_state] = (state, skill_id)
                estimate = _heuristic(next_state, required_closure)
                heapq.heappush(
                    frontier,
                    (
                        new_cost + estimate,
                        next(counter),
                        new_cost,
                        next_state,
                    ),
                )

    if final_state is None:
        return {
            "status": "no_path",
            "message": (
                "No valid learning sequence was found. "
                "Check whether the prerequisite data contains a cycle."
            ),
            "learning_steps": [],
            "total_steps": 0,
            "states_explored": explored,
        }

    ordered_ids = _reconstruct_path(came_from, final_state)
    steps = []

    for number, skill_id in enumerate(ordered_ids, start=1):
        skill = skill_map[skill_id]
        steps.append({
            "step": number,
            "skill_id": skill_id,
            "skill_name": skill.get("name", skill_id),
            "category": skill.get("category", ""),
            "description": skill.get("description", ""),
            "prerequisites": sorted(_get_prerequisites(skill)),
        })

    return {
        "status": "success",
        "message": "A valid minimum-step learning sequence was found.",
        "learning_steps": steps,
        "total_steps": len(steps),
        "states_explored": explored,
        "search_algorithm": "A*",
        "path_cost": len(steps),
    }


def plan_career_pathway(career_id, current_skills):
    """Load project data and build a pathway for a career ID."""
    careers = load_careers()
    skills = load_skills()

    career = next(
        (item for item in careers if item.get("id") == career_id),
        None,
    )

    if career is None:
        raise ValueError(f"Career ID not found: {career_id}")

    result = astar_skill_pathway(
        skills=skills,
        current_skills=current_skills,
        target_skills=career.get("required_skills", []),
    )

    result["career_id"] = career_id
    result["career_name"] = career.get("name", career_id)
    return result


if __name__ == "__main__":
    skills_data = load_skills()
    skills_by_id = {item["id"]: item for item in skills_data}

    # Demonstration: start with logical thinking and plan toward programming.
    target_id = "programming"
    starting_skills = ["logical_thinking"]

    result = astar_skill_pathway(
        skills=skills_data,
        current_skills=starting_skills,
        target_skills=[target_id],
    )

    print("A* Skill Pathway")
    print("----------------")
    print("Status:", result["status"])
    print(result["message"])
    print("Steps:", result["total_steps"])
    print("States explored:", result["states_explored"])

    for step in result["learning_steps"]:
        print(f"{step['step']}. {step['skill_name']} ({step['skill_id']})")
