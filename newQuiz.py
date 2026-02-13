import time

# Questions and answers stored as tuples in a list
quiz = [
    ("What is element 118:", "oganesson"),
    ("What is the atomic number of hassium:", "108"),
    ("What's the symbol for tungsten:", "w"),
    ("How many protons does uranium have:", "92"),
    ("E = mc² is the formula for the theory of special _____:", "relativity"),
    ("What's the most radioactive isotope of polonium:", "po-210"),
    ("Current flows opposite to the flow of:", "electron"),
    ("Find time in hours an object takes to travel 90km at 60kmph:", "1.5"),
    ("If a device changes 10V to 1V but increases the ampere, what is the device called:", "transformer"),
    ("How many terminals does a battery have:", "2"),
]

def admin_mode():
    print("\n--- Admin Mode ---")
    time.sleep(1)
    print("Displaying all questions and answers:\n")
    for i, (q, a) in enumerate(quiz, start=1):
        print(f"Q{i}: {q} A{i}: {a}")
        time.sleep(1)

def student_mode():
    print("\nContinuing as a student...")
    time.sleep(1)
    
    print("Please enter your details:")
    name = input("Name: ").strip()
    age = input("Age: ").strip()
    student_class = input("Class: ").strip()
    phone = input("Phone Number: ").strip()

    print("\nPlease review your details:")
    print(f"Name: {name}\nAge: {age}\nClass: {student_class}\nPhone: {phone}")
    time.sleep(3)

    print("\nInitializing quiz...")
    time.sleep(1)
    print("Instructions:")
    print("• This quiz contains questions from Physics and Chemistry.")
    print("• Each correct answer gives you 1 mark.")
    print("• Results will be shown at the end.\n")
    time.sleep(2)

    marks = 0
    for i, (question, answer) in enumerate(quiz, start=1):
        user_input = input(f"Q{i}: {question} ").strip().lower()
        if user_input == answer.lower():
            marks += 1
        time.sleep(0.5)

    print("\n--- Result ---")
    print(f"Name: {name}")
    print(f"Class: {student_class}")
    print(f"Phone: {phone}")
    print(f"Age: {age}")
    print(f"Marks: {marks}/10")

    if marks >= 8:
        print("🌟 Excellent! Well done!")
    elif marks >= 5:
        print("👍 Good job! But there's room to improve.")
    else:
        print("👀 Keep trying! Practice makes perfect.")

def main():
    print("Welcome to the Greatest Python Quiz!")
    time.sleep(1)

    admin = input("Are you an admin (y/n)?: ").strip().lower()
    
    if admin == 'y':
        code = input("Enter admin code: ").strip()
        if code == '1234':
            admin_mode()
        else:
            print("Wrong code.")
            student_mode()
    elif admin == 'n':
        student_mode()
    else:
        print("Invalid input. Please restart the quiz and enter 'y' or 'n'.")

# Run the program
if __name__ == "__main__":
    main()
