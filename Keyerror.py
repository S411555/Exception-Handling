try:
    student = {
        "name": "Ali",
        "age": 20
    }

    print(student["marks"])

except KeyError:
    print("Error: Key does not exist!")
