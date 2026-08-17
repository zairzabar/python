#lists

marks = [90, 83, 76, 92, 45, 60]
print(marks)
print(type(marks))
print(len(marks))
print(marks[1])

#list slicing
print(marks[1:4]) #from index 1 to index 4 (last index not included)
print(marks[:4]) #from 0 to 4
print(marks[1:]) #from 1 to end
print(marks[-3:-1])

#list methods
list = [2, 1, 4]

list.append(3)
print(list)

list.sort()
print(list)

list.sort(reverse=True)
print(list)

list.reverse()
print(list)

list.insert(2, 5)
print(list)