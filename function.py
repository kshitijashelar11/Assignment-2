# 1. Positive, Negative or Zero
def check_number(n):
    if n > 0:
        print("Positive")
    elif n < 0:
        print("Negative")
    else:
        print("Zero")

check_number(-5)

# 2. Even or Odd
def even_odd(n):
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")

even_odd(8)

# 3. Greater of Two Numbers
def greater(a, b):
    if a > b:
        return a
    else:
        return b

print("Greater =", greater(10, 20))

# 4. Eligible to Vote
def check_vote(age):
    if age >= 18:
        print("Eligible to Vote")
    else:
        print("Not Eligible to Vote")

check_vote(18)

# 5. Divisible by 5
def divisible_by_5(n):
    if n % 5 == 0:
        print("Divisible by 5")
    else:
        print("Not Divisible by 5")

divisible_by_5(25)
# 6. Leap Year
def leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print("Leap Year")
    else:
        print("Not Leap Year")

leap_year(2024)

# 7. Vowel or Consonant
def vowel_consonant(ch):
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")

vowel_consonant('a')

# 8. Largest Among Three Numbers
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print("Largest =", largest(10, 20, 30))

# 9. Sum from 1 to 100
def sum_100():
    total = 0
    for i in range(1, 101):
        total += i
    return total

print("Sum =", sum_100())

# 10. Multiplication Table
def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

table(5)
# 11. Square of a Number
def square(n):
    return n * n

print("Square =", square(6))

# 12. Factorial Using Loop
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print("Factorial =", factorial(5))

# 13. Prime Number
def prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

if prime(7):
    print("Prime")
else:
    print("Not Prime")

# 14. Sum of Digits
def sum_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

print("Sum of Digits =", sum_digits(123))

# 15. Sum from 1 to n
def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print("Sum =", sum_n(10))