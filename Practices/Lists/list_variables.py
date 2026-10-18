# a = [1,2,3]
# b = a
# a = [4,5,6,7,8,"aa"]
# print("changed complete list")
# print(a, b)
# a[0] = 11
# print(a, b)

# b = a.copy()
# a[0]=11
# print(a,b)

a = [1,2,3]
b = a 
print(b)

a[0] = 11
print(a,b) # b is also changed because b is a reference to a, not a copy.

##### string

a = "abc"
b = a
print(b)
a = "xyz"
print(a,b) # b is not changed because strings are immutable in Python, so a new string is created when we assign a new value to a.
 
########## list methods
# https://pynative.com/python-list-exercise-with-solutions/


l = [100, 50, 400, 500]
# Change Element: Change the second element of a list to 200 and print the updated list.
l[1] = 200
print(l)
# Append Element: Add 600 o the end of a list and print the new list.
l.append(600)
print(l)
# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
l.insert(2, 300)
print(l)
# Remove Element (by value): Remove 600 from the list and print the list.
l.remove(600)
print(l)
# Remove Element (by index): Remove the element at index 0 from the list print the list.
l.pop(0)
print(l)

### Exercise 3. Sum and Average of All Numbers in a List

l = [10, 20, 30, 40, 50]
# Calculate the sum of all numbers in the list and print the result.
print(f"Sum: {sum(l)}")
# Calculate the average of all numbers in the list and print the result.
print(f'Average: {sum(l)/len(l)}')



### Exercise 4. Find Maximum and Minimum from List

l = [45, 12, 89, 2, 67]
# Find the maximum number in the list and print it.
print(f"Maximum: {max(l)}")
# Find the minimum number in the list and print it.
print(f'Minimum: {min(l)}')


### Exercise 5. Calculate the Product of All Elements

l = [2, 3, 5, 7]
import math
# print(f'Product: {math.product(l)}')
print(f'{l}')
from functools import reduce
print(reduce(lambda x, y : x * y , l))
# product of list using lambda and reduce


### Exercise 6. Count Even and Odd Numbers
l = [10, 21, 4, 45, 66, 93, 11]
e_count = o_count = 0
for x in l:
    if x % 2 == 0:
        e_count += 1
    else:
        o_count += 1
print(f'Event numbers: {e_count} \nOdd numbers: {o_count}')


#### Exercise 7. Reverse a List
l = [100, 200, 300, 400, 500]
print(f'Reversed List: {l[::-1]}')

#### Exercise 8. Sort a List of Numbers
l = [56, 12, 89, 3, 22]
l.sort()
print(f'Sorted List: {l}')

### Exercise 9. Create a Copy of a List
l = ["Apple", "Banana", "Cherry"]
print(f'Orginal: {l}')
print(f'Copy: {l.copy()}')


### Exercise 10. Combine Two Lists
A= ["Physics", "Chemistry"]
B= ["Maths", "Biology"]
print(f'Combined List: {A + B}')


### Exercise 11. List Slicing: Extract Middle Elements
l = [10, 20, 30, 40, 50, 60, 70]
print(l[2:4]) ### [start, end] - (end is exclusive)
print(l[len(l)//2 - 1: len(l)//2 + 2]) # middle two elements