x = 10 #global variable
print(type(x))

#assiginging multiple variables
a, b, c = 1, 2.5, "Hello"
print(a)
print(b)
print(c)

def my_function():
    x = 5 #local variable
    print(x)
    #modifying global variable

my_function()

#variable challenge
# Create a variable m and assign it the value 5
# Create a variable n and assign it the value "John"
# Use the type() function to print the type of m

m = 5
n = "John"
print(type(m))