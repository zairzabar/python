str1 = "String 1"
str2 = 'String 2'

print(str1)
print(str2)

# operations
# Concatenation
str3 = str1 + " " + str2
print(str3)

# Repetition
str4 = str1 * 3
print(str4)

# Indexing
print(str1[0]) # first character
print(str1[-1]) # last character

# Slicing
print(str1[0:6]) # first 6 characters
print(str1[7:12]) # second 5 characters

# String methods
print(str1.upper()) # convert to uppercase
print(str1.lower()) # convert to lowercase
print(str1.replace("String", "Text")) # replace substring

# String formatting
name = "Zair"
age = 29
# Using f-string (Python 3.6+)
print(f"My name is {name} and I am {age} years old.")

# Using format() method
print("My name is {} and I am {} years old.".format(name, age))

# Using % operator
print("My name is %s and I am %d years old." % (name, age))

# String challenge
# Create a variable str5 and assign it the value "Python"
# Use string methods to convert str5 to uppercase and print it
str5 = "Python"
print(str5.upper())

# Use string methods to convert str5 to lowercase and print it
print(str5.lower())

# Use string methods to replace "Python" with "Java" in str5 and print it
print(str5.replace("Python", "Java"))