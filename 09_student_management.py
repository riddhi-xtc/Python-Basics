print("================================")
print("     STUDENT MANAGEMENT SYSTEM")
print("================================")

students = []

number = int(input("How many students do you want to add? "))

for i in range(number):
    name = input("Enter student name: ")
    students.append(name)

print("\n======= STUDENT LIST =======")

for i in range(len(students)):
    print(i + 1, ".", students[i])

print("============================")
print("Total students:", len(students))