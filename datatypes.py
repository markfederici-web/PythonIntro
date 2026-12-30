# Demonstration of common Python data types
# more notes on line 2
# Integer: a whole number
age = 25

# Float: a number with a decimal point
height = 1.75

# String: text enclosed in quotes
name = "Alex"

# Boolean: True or False
is_student = True

# List: an ordered, changeable collection
favorite_colors = ["blue", "green", "red"]

# Tuple: an ordered, unchangeable collection
coordinates = (10, 20)

# Dictionary: key-value pairs
person = {
    "name": name,
    "age": age,
    "is_student": is_student,
}

# Set: an unordered collection of unique values
unique_numbers = {1, 2, 3, 3}

# None: represents no value
result = None

print("Data type examples:")
print(f"name: {name} ({type(name).__name__})")
print(f"age: {age} ({type(age).__name__})")
print(f"height: {height} ({type(height).__name__})")
print(f"is_student: {is_student} ({type(is_student).__name__})")
print(f"favorite_colors: {favorite_colors} ({type(favorite_colors).__name__})")
print(f"coordinates: {coordinates} ({type(coordinates).__name__})")
print(f"person: {person} ({type(person).__name__})")
print(f"unique_numbers: {unique_numbers} ({type(unique_numbers).__name__})")
print(f"result: {result} ({type(result).__name__})")
