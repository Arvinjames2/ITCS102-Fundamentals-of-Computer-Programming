def my_factorial(num):
    fact = 1
    for x in range(num, 0, -1):
        fact *= x
    return fact

print("Output:", my_factorial(20))
print("Output:", my_factorial(18))
print("Output:", my_factorial(16))
print("Output:", my_factorial(14))
print("Output:", my_factorial(12))
print("Output:", my_factorial(10))