print("=== Enrollment System ==")
name = input("Full Name: ")
address = input("Adress: ")
age = int(input("Age: "))

courses = ["BSIT","BSCS","BSIS"]
print("\nCourses: ")
for i, c in enumerate(courses, 1):
	print(f"{i}. {c}")
course_choice = int(input("Select Course Number: "))
selected_course = courses[course_choice - 1]

subjects = int(input("Number of Subjects: "))
rate = 1600
total = subjects + rate

print("\n--- Enrollment Summary ---")
print("Name: ", name)
print("Address: ", address)
print("Age: ", age)
print("Course: ", selected_course)
print("Subjects: ", subjects)
print("Total Payment: P", total)
print("Welcome to Dr.Yanga!!! Dycian Thank you for enrolling!!!")
print("Feature branch ready")
