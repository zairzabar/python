#dictionaries are used to store data values in key:value pairs

info = {
     "name": "Zair",
     "age": 29,
     "is_adult": True,
     "subjects": ["Math", "Science", "English"],
     "topics": ("Python", "Django", "Flask")
}

print(info)

print(info["topics"][1]) #accessing value using key

#nested dictionary

student = {
    "name" : "Zair",
    "age" : 29,
    "marks" : {
        "math" : 85,
        "science" : 90,
        "english" : 88
    }
}

print(student["marks"]["science"]) #accessing value from nested dictionary