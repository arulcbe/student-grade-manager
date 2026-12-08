students = []


def get_grade(mark):
    """Return letter grade A-E for a valid mark between 0 and 100."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student():
    """Prompt for student name and valid mark, then store in students list."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Name cannot be empty. Please try again.")

    while True:
        raw_mark = input(f"Enter mark for {name} (0-100): ").strip()
        try:
            mark = float(raw_mark)
            if 0 <= mark <= 100:
                # Store as int if whole number (e.g., 92.0 -> 92) for clean display
                if mark.is_integer():
                    mark = int(mark)
                break
            else:
                print("Invalid mark: must be between 0 and 100.")
        except ValueError:
            print("Invalid input: please enter a numeric mark.")

    grade = get_grade(mark)
    students.append({"name": name, "mark": mark, "grade": grade})
    print(f"Added {name} (Mark: {mark}, Grade: {grade}).\n")


def show_results():
    """Print aligned results table along with class average, highest, and lowest."""
    if not students:
        print("\nNo students added yet. Add at least one student first.\n")
        return

    print("\n" + f"{'Name':<15} {'Mark':<8} {'Grade':<5}")
    print("-" * 30)

    for student in students:
        print(f"{student['name']:<15} {student['mark']:<8} {student['grade']:<5}")

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("-" * 30)
    print(f"Average: {average:.1f}   Highest: {highest}   Lowest: {lowest}\n")


def main():
    """Run the main interactive menu loop."""
    while True:
        print("=== Student Grade Manager ===")
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip().lower()

        if choice in ("1", "add", "a"):
            add_student()
        elif choice in ("2", "show", "s"):
            show_results()
        elif choice in ("3", "quit", "q", "exit"):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()