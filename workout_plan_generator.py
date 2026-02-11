from typing import Set
from logic import generate_plan_text

GOALS: Set[str] = {"fat loss", "muscle"}
LEVELS: Set[str] = {"beginner", "intermediate", "advanced"}


def normalize(text: str) -> str:
    return text.strip().lower()


def get_int_input(prompt: str, min_val: int, max_val: int) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
        except ValueError:
            print(f"❌ Please enter a number between {min_val} and {max_val}.")
            continue

        if min_val <= val <= max_val:
            return val
        print(f"❌ Please enter a number between {min_val} and {max_val}.")


def get_choice_input(prompt: str, choices: Set[str]) -> str:
    while True:
        val = normalize(input(prompt))
        if val in choices:
            return val
        print(f"❌ Invalid option. Choose from: {', '.join(sorted(choices))}")


def main() -> None:
    print("Workout Plan Generator")
    print("----------------------")

    goal = get_choice_input("Goal (fat loss / muscle): ", GOALS)
    level = get_choice_input("Experience (beginner / intermediate / advanced): ", LEVELS)
    days = get_int_input("Days per week (1-7): ", 1, 7)

    print("\n" + generate_plan_text(goal, level, days))


if __name__ == "__main__":
    main()
