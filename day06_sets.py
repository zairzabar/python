#sets are unordered collections of unique elements. They are useful for storing data where duplicates are not allowed and for performing mathematical set operations like union, intersection, and difference.
#sets are mutable but the elements contained in a set must be immutable (e.g., numbers, strings, tuples).

my_set = {1, 2, 3, 4, 5, 2, 3}  # duplicates will be removed automatically

print(my_set)

#to create an empty set, you must use the set() function, not {} which creates an empty dictionary.

my_set_2 = set()

#set methods

my_set.add(6)  # add an element to the set
my_set.remove(3)  # remove an element from the set
my_set.discard(10)  # remove an element from the set if it exists

print(my_set)