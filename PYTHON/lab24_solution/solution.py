import csv
import os
FILENAME = "students_data.csv"
def print_header(title):
    print(title)
    print(f"{'Roll No':<12}{'Name':<18}{'Subject':<14}Marks")
    print("-" * 52)
def print_student(row):
    print(f"{row['RollNo']:<12}{row['Name']:<18}{row['Subject']:<14}{row['Marks']}")
def read_all_students(filename):
    count = 0
    print_header("================= ALL ENROLLED STUDENTS =================")
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print_student(row)
            count = count + 1
    print("=" * 52)
    print(f"Total Records: {count}")
def filter_students_above_threshold(filename, threshold=50):
    count = 0
    print_header(f"============= STUDENTS WITH MARKS > {threshold} =============")
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row['Marks']) > threshold:
                print_student(row)
                count = count + 1
    print("=" * 52)
    print(f"Qualified Students Count: {count}")
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerow([101, "Aman", "Python", 85])
        writer.writerow([102, "Riya", "Python", 92])
        writer.writerow([103, "Karan", "Python", 45])
        writer.writerow([104, "Neha", "Python", 78])
        writer.writerow([105, "Rohit", "Python", 38])
        writer.writerow([106, "Pooja", "Python", 62])
print("=============================================")
print("     STUDENT RESULT ANALYSIS SYSTEM")
print("=============================================")
while True:
    print("\nSelect an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    choice = input("\nEnter choice (1-3): ")
    if choice == "1":
        read_all_students(FILENAME)
    elif choice == "2":
        filter_students_above_threshold(FILENAME)
    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2 or 3.")
