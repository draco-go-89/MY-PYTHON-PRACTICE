students = [
    {
        "name": "Dhrubo",
        "age": 20
    },
    {
        "name": "Draco",
        "age": 21
    },
    {
        "name": "Alien",
        "age": 19
    }
]

print(students[0]["name"])
print(students[0]["age"])

print("---------")
for student in students:
    print(student["name"])