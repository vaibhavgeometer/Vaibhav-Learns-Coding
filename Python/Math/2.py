import math

# Check whether a number is prime or not
def is_prime(x: int) -> bool:
    if x < 2:
        return False
    if x < 4:
        return True
    if x%2 == 0 or x%3 == 0:
        return False
    for i in range(5, math.isqrt(x)+1, 6):
        if x%i == 0 or x%(i+2) == 0:
            return False
    return True

# Generates list of prime numbers less than or equal to x
def list_of_primes(x: int) -> list:
    a = []
    if x < 2:
        return a
    for i in range(2, x+1):
        if is_prime(i) == True:
            a.append(i)
    return a

print(list_of_primes(100))

'''
Output:
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
'''
