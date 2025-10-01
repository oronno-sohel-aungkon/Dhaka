# age_counter.py
# Simple age counter with input validation (one file)

def is_integer(value: str) -> bool:
    try:
        int(value)
        return True
    except ValueError:
        return False

def main():
    print("Age Counter (check age even/odd and validity)")
    age_input = input("Enter age: ").strip()

    if not is_integer(age_input):
        print("Error: age must be an integer number.")
        return

    age = int(age_input)

    if age < 0:
        print("Error: age cannot be negative.")
        return

    parity = "even" if age % 2 == 0 else "odd"
    print(f"Entered age: {age} -> {parity}")

    # Example extra logic (optional)
    if 0 <= age <= 12:
        group = "Child"
    elif 13 <= age <= 19:
        group = "Teen"
    elif age >= 20:
        group = "Adult"
    else:
        group = "Unknown"

    print(f"Group: {group}")

if __name__ == "__main__":
    main()
