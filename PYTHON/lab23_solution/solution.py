import os
FILENAME = "student_marks.txt"
def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")
def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print("No records found. File does not exist.")
        return
    names = []
    marks_list = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line != "":
                name, marks = line.split(",")
                names.append(name)
                marks_list.append(int(marks))
    if len(marks_list) == 0:
        print("No records found. File is empty.")
        return
    print("=============== STUDENT MARKS LEDGER ===============")
    print(f"{'No.':<6}{'Student Name':<21}Marks Obtained")
    print("-" * 52)
    for i in range(len(names)):
        print(f"{i + 1:<6}{names[i]:<21}{marks_list[i]}")
    total_marks = sum(marks_list)
    average = total_marks / len(marks_list)
    print("=" * 52)
    print(f"Total Students : {len(marks_list)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("=" * 52)
if not os.path.exists(FILENAME):
    with open(FILENAME, "w") as file:
        file.write("Aman,85\nRiya,92\nKaran,78\n")
print("=============================================")
print("     STUDENT MARKS FILE HANDLING TOOL")
print("=============================================")
while True:
    print("\nSelect an operation:")
    print("1. Add & Store Student Marks")
    print("2. Display Records & Class Average")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ")
    if choice == "1":
        name = input("Enter Student Name: ").strip()
        marks = input("Enter Marks (0-100): ").strip()
        if name == "" or "," in name:
            print("Invalid name. It cannot be empty or contain a comma.")
        elif not marks.isdecimal() or int(marks) > 100:
            print("Invalid marks. Enter a whole number from 0 to 100.")
        else:
            store_student(FILENAME, name, int(marks))
    elif choice == "2":
        display_and_calculate_average(FILENAME)
    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2 or 3.")
