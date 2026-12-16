"""Task 9: Disease Diagnosis Program - Jeshi Hospital"""


def diagnose(s1, s2):
    """Match a pair of symptoms (in any order) to a diagnosis."""
    pair = {s1, s2}
    if pair == {"fever", "headache"}:
        return "Malaria"
    elif pair == {"fever", "abdominal pain"}:
        return "Typhoid"
    elif pair == {"cough", "chest pain"}:
        return "Pneumonia"
    elif pair == {"frequent urination", "excessive thirst"}:
        return "Diabetes"
    else:
        return "Unrecognized symptom combination. Please consult a doctor for a full examination."


def main():
    # a. Welcome message
    print("Welcome to Jeshi Hospital")
    print("-" * 40)

    # b. Patient details
    name = input("Patient name: ")
    gender = input("Gender: ")
    age = input("Age: ")
    residence = input("Place of residence: ")

    # c. Two symptoms
    print("\nSymptoms options: fever, headache, abdominal pain, cough,")
    print("chest pain, frequent urination, excessive thirst")
    symptom1 = input("Symptom 1: ").strip().lower()
    symptom2 = input("Symptom 2: ").strip().lower()

    # d & e. Diagnosis (with fallback for unrecognized combinations)
    diagnosis = diagnose(symptom1, symptom2)

    # f. Formatted output
    print("\n" + "=" * 40)
    print("PATIENT DIAGNOSIS REPORT".center(40))
    print("=" * 40)
    print(f"{'Name':<18}: {name}")
    print(f"{'Gender':<18}: {gender}")
    print(f"{'Age':<18}: {age}")
    print(f"{'Residence':<
             18}: {residence}")
    print("-" * 40)
    print(f"{'Symptom 1':<18}: {symptom1.title()}")
    print(f"{'Symptom 2':<18}: {symptom2.title()}")
    print(f"{'Diagnosis':<18}: {diagnosis}")
    print("=" * 40)


if __name__ == "__main__":
    main()
    