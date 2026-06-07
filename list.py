# 1. Create a list of 10 numbers and print all elements
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
for i in numbers:
    print(i)

# 2. Find the largest element in a list
numbers = [10, 25, 8, 45, 12]
largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("Largest element =", largest)

# 3. Find the smallest element in a list
numbers = [10, 25, 8, 45, 12]
smallest = numbers[0]

for i in numbers:
    if i < smallest:
        smallest = i

print("Smallest element =", smallest)

# 4. Calculate the sum of all elements
numbers = [10, 20, 30, 40, 50]
total = 0

for i in numbers:
    total += i

print("Sum =", total)

# 5. Calculate the average of all elements
numbers = [10, 20, 30, 40, 50]
total = sum(numbers)
average = total / len(numbers)

print("Average =", average)
# 6. Count even numbers in a list
numbers = [10, 15, 20, 25, 30, 35]
count = 0

for i in numbers:
    if i % 2 == 0:
        count += 1

print("Even numbers =", count)

# 7. Create a new list with odd numbers only
numbers = [10, 15, 20, 25, 30, 35]
odd_list = []

for i in numbers:
    if i % 2 != 0:
        odd_list.append(i)

print("Odd numbers =", odd_list)

# 8. Check whether an element exists in a list
numbers = [10, 20, 30, 40, 50]
element = 30

if element in numbers:
    print("Element found")
else:
    print("Element not found")

# 9. Reverse a list without using reverse()
numbers = [10, 20, 30, 40, 50]
reversed_list = []

for i in range(len(numbers)-1, -1, -1):
    reversed_list.append(numbers[i])

print("Reversed List =", reversed_list)
# 10. Find the second largest element in a list
numbers = [10, 25, 45, 30, 15]

numbers.sort()

print("Second Largest Element =", numbers[-2])