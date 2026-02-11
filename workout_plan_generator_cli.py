import argparse
from dataclasses import dataclass
from typing import Dict, List, Tuple, Set

GOALS: Set[str] = {"fat loss", "muscle"}
LEVELS: Set[str] = {"beginner", "intermediate", "advanced"}


@dataclass
class Exercise:
    name: str
    sets: int
    reps: str


def rep_scheme(goal: str, level: str) -> Tuple[int, str]:
    if goal == "fat loss":
        if level == "beginner":
            return 3, "10-15"
        if level == "intermediate":
            return 3, "8-15"
        return 4, "8-15"

    if level == "beginner":
        return 3, "8-12"
    if level == "intermediate":
        return 4, "6-12"
    return 4, "5-10"


def choose_split(days: int, goal: str, level: str) -> List[str]:
    if days == 1:
        return ["Full Body"]
    if days == 2:
        return ["Upper Body", "Lower Body"]

    if days == 3:
        if goal == "fat loss" or level == "beginner":
            return ["Full Body", "Full Body", "Full Body"]
        return ["Push", "Pull", "Legs"]

    if days == 4:
        return ["Upper (Push focus)", "Lower", "Upper (Pull focus)", "Lower + Accessories"]

    if days == 5:
        return ["Push", "Pull", "Legs", "Upper", "Lower"]

    base = ["Push", "Pull", "Legs", "Push", "Pull", "Legs"]
    if days == 7:
        base.append("Conditioning")
    return base


def library() -> Dict[str, List[str]]:
    return {
        "Full Body": [
            "Squat / Leg Press",
            "Bench Press / Dumbbell Press",
            "Lat Pulldown / Pull-up",
            "Romanian Deadlift",
            "Shoulder Press",
            "Plank / Ab Wheel",
        ],
        "Push": [
            "Bench Press / Dumbbell Press",
            "Incline Press",
            "Shoulder Press",
            "Lateral Raises",
            "Triceps Pushdown",
        ],
        "Pull": [
            "Row (Machine/Barbell)",
            "Lat Pulldown / Pull-up",
            "Face Pulls",
            "Biceps Curl",
        ],
        "Legs": [
            "Squat / Leg Press",
            "Romanian Deadlift",
            "Leg Curl",
            "Leg Extension",
            "Calf Raises",
        ],
        "Conditioning": [
            "Incline Walk (20-30 min)",
            "Bike / Row (15-20 min)",
            "Mobility",
        ],
    }


def build_day_plan(day: str, goal: str, level: str) -> List[Exercise]:
    ex_lib = library()
    sets, reps = rep_scheme(goal, level)

    exercises = ex_lib.get(day, [])
    return [Exercise(e, sets, reps) for e in exercises]


def generate_plan(goal: str, level: str, days: int) -> str:
    split = choose_split(days, goal, level)
    lines: List[str] = []

    lines.append("WORKOUT PLAN")
    lines.append(f"Goal: {goal} | Level: {level} | Days: {days}")
    lines.append("-" * 40)

    for i, day in enumerate(split, 1):
        lines.append(f"Day {i}: {day}")
        for ex in build_day_plan(day, goal, level):
            lines.append(f"  - {ex.name}: {ex.sets} x {ex.reps}")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Workout Plan Generator (CLI)")
    parser.add_argument("--goal", required=True, choices=GOALS)
    parser.add_argument("--level", required=True, choices=LEVELS)
    parser.add_argument("--days", required=True, type=int, choices=range(1, 8))

    args = parser.parse_args()

    plan = generate_plan(args.goal, args.level, args.days)
    print(plan)


if __name__ == "__main__":
    main()
