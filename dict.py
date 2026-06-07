# 1. Create a dictionary and print it
student = {"name": "Kshitija", "age": 19, "city": "Pune"}
print(student)

# 2. Print all keys
student = {"name": "Kshitija", "age": 19, "city": "Pune"}

for key in student.keys():
    print(key)

# 3. Print all values
student = {"name": "Kshitija", "age": 19, "city": "Pune"}

for value in student.values():
    print(value)

# 4. Add a new key-value pair
student = {"name": "Kshitija", "age": 19}
student["city"] = "Pune"

print(student)

# 5. Update value of an existing key
student = {"name": "Kshitija", "age": 19}
student["age"] = 20

print(student)
# 6. Check whether a key exists
student = {"name": "Kshitija", "age": 19}

if "age" in student:
    print("Key exists")
else:
    print("Key does not exist")

# 7. Remove a key-value pair
student = {"name": "Kshitija", "age": 19, "city": "Pune"}

del student["city"]

print(student)

# 8. Count total key-value pairs
student = {"name": "Kshitija", "age": 19, "city": "Pune"}

print("Total pairs =", len(student))

# 9. Print all keys and values
student = {"name": "Kshitija", "age": 19, "city": "Pune"}

for key, value in student.items():
    print(key, ":", value)
    # 10. Find student with highest marks

students = {
    "Amit": 85,
    "Priya": 92,
    "Rahul": 78,
    "Sneha": 95
}

highest_student = max(students, key=students.get)

print("Student with highest marks =", highest_student)
print("Marks =", students[highest_student])