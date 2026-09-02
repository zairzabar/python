#while loop
i = 0

while i < 5:
    print("hello")
    i += 1

#for loop
for i in range(5):
    print("hello")

i = 1
while i <= 100:
    print(i)
    i += 1

i = 100
while i >= 1:
    print(i)
    i -= 1

# j = int(input("Enter a number: "))
j = 5
k = 1
while k <= 10:
    print(f"{j} x {k} = {j * k}")
    k += 1

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

m = 0
while m < len(nums):
    print(nums[m])
    m += 1

n = 0
while n < len(nums):
    print(nums[n])
    if nums[n] == 36:
        break
    n += 1