veg = ["potato", "tomato", "onion", "carrot"]

for item in veg:
    print(item)

for i in range(2, 101, 2):
    print(i)

for i in range(100, 0, -1):
    print(i)

n = 50
sum = 0
for i in range(n + 1):
    sum += i
print(f"Sum of first {n} natural numbers is: {sum}")

#factorial of a number
num = 10
fact = 1
for i in range(1, num + 1):
    fact = fact * i

print(f"Factorial of {num} is: {fact}")
