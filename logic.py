from dataclasses import dataclass
from typing import List, Dict, Any


# ===============================
# DATA MODEL
# ===============================

@dataclass
class Exercise:
    name: str
    sets: int
    reps: str
    effort: str = ""


# ===============================
# RULE CONSTANTS
# ===============================

SETS = 3

REPS_BY_TYPE = {
    "compound": "8-10",
    "isolation": "10-12",
    "abs": "12-15",
    "conditioning": "time"
}


# ===============================
# EXERCISE LIBRARY (TYPED)
# ===============================

def library():
    return {
        "Push": [
            {"name": "Bench Press / Dumbbell Press", "type": "compound"},
            {"name": "Incline Press", "type": "compound"},
            {"name": "Shoulder Press", "type": "compound"},
            {"name": "Lateral Raises", "type": "isolation"},
            {"name": "Triceps Pushdown", "type": "isolation"},
            {"name": "Overhead Triceps Extension", "type": "isolation"},
        ],
        "Pull": [
            {"name": "Row (Machine/Barbell)", "type": "compound"},
            {"name": "Lat Pulldown / Pull-up", "type": "compound"},
            {"name": "Chest-Supported Row", "type": "compound"},
            {"name": "Face Pulls", "type": "isolation"},
            {"name": "Biceps Curl", "type": "isolation"},
            {"name": "Hammer Curl", "type": "isolation"},
        ],
        "Legs": [
            {"name": "Squat / Leg Press", "type": "compound"},
            {"name": "Romanian Deadlift", "type": "compound"},
            {"name": "Leg Curl", "type": "isolation"},
            {"name": "Leg Extension", "type": "isolation"},
            {"name": "Calf Raises", "type": "isolation"},
            {"name": "Cable Crunch", "type": "abs"},
        ],
        "Full Body": [
            {"name": "Squat / Leg Press", "type": "compound"},
            {"name": "Bench Press / Dumbbell Press", "type": "compound"},
            {"name": "Lat Pulldown / Pull-up", "type": "compound"},
            {"name": "Romanian Deadlift", "type": "compound"},
            {"name": "Shoulder Press", "type": "compound"},
            {"name": "Plank / Ab Wheel", "type": "abs"},
        ],
        "Conditioning": [
            {"name": "Incline Walk (20–30 min)", "type": "conditioning"},
            {"name": "Bike / Row (15–20 min)", "type": "conditioning"},
            {"name": "Mobility (10 min)", "type": "conditioning"},
        ],
    }


# ===============================
# SPLIT LOGIC
# ===============================

def choose_split(days: int, level: str) -> List[str]:
    if days <= 2:
        return ["Full Body"] * days

    if days == 3:
        return ["Push", "Pull", "Legs"]

    if days >= 4:
        base = ["Push", "Pull", "Legs"]
        while len(base) < days:
            base.append("Conditioning")
        return base[:days]

    return ["Full Body"]


# ===============================
# EFFORT LOGIC
# ===============================

def effort_pattern(level: str, mode: str) -> str:
    if mode == "none":
        return ""

    if mode == "rir":
        if level == "beginner":
            return "RIR 4/3/2"
        if level == "intermediate":
            return "RIR 3/2/1"
        return "RIR 2/1/0"

    if mode == "rpe":
        if level == "beginner":
            return "RPE 6/7/8"
        if level == "intermediate":
            return "RPE 7/8/9"
        return "RPE 8/9/10"

    return ""


# ===============================
# BUILD PLAN
# ===============================

def build_day_plan(theme: str, level: str, effort_mode: str) -> List[Exercise]:
    lib = library()
    exercises = lib.get(theme, [])
    effort = effort_pattern(level, effort_mode)

    plan = []

    for item in exercises:
        ex_type = item["type"]

        if ex_type == "conditioning":
            plan.append(
                Exercise(
                    name=item["name"],
                    sets=1,
                    reps="as prescribed",
                    effort=""
                )
            )
        else:
            plan.append(
                Exercise(
                    name=item["name"],
                    sets=SETS,
                    reps=REPS_BY_TYPE[ex_type],
                    effort=effort
                )
            )

    return plan


def generate_plan_structured(goal: str, level: str, days: int, effort_mode: str):
    split = choose_split(days, level)
    output = []

    for i, theme in enumerate(split, start=1):
        output.append({
            "day_number": i,
            "theme": theme,
            "exercises": build_day_plan(theme, level, effort_mode)
        })

    return output


def generate_plan_text(goal: str, level: str, days: int, effort_mode: str):
    structured = generate_plan_structured(goal, level, days, effort_mode)

    lines = []
    lines.append("WORKOUT PLAN")
    lines.append(f"Goal: {goal}")
    lines.append(f"Level: {level}")
    lines.append(f"Days: {days}")
    lines.append("")

    for day in structured:
        lines.append(f"Day {day['day_number']} - {day['theme']}")
        for ex in day["exercises"]:
            effort = f" | {ex.effort}" if ex.effort else ""
            lines.append(f"  {ex.name}: {ex.sets} x {ex.reps}{effort}")
        lines.append("")

    return "\n".join(lines)
