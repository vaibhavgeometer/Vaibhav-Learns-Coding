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

for i in range(2,33):
    a = 2**i - 1
    truth = is_prime(2**i - 1)
    if truth == True:
        print("2^" + str(i) + " - 1 = " + str(a) + " is PRIME. ✅")
    if truth == False:
        print("2^" + str(i) + " - 1 = " + str(a) + " is NOT prime. ❌")
print(list_of_primes(100))

'''
Output:
2^2 - 1 = 3 is PRIME. ✅
2^3 - 1 = 7 is PRIME. ✅
2^4 - 1 = 15 is NOT prime. ❌
2^5 - 1 = 31 is PRIME. ✅
2^6 - 1 = 63 is NOT prime. ❌
2^7 - 1 = 127 is PRIME. ✅
2^8 - 1 = 255 is NOT prime. ❌
2^9 - 1 = 511 is NOT prime. ❌
2^10 - 1 = 1023 is NOT prime. ❌
2^11 - 1 = 2047 is NOT prime. ❌
2^12 - 1 = 4095 is NOT prime. ❌
2^13 - 1 = 8191 is PRIME. ✅
2^14 - 1 = 16383 is NOT prime. ❌
2^15 - 1 = 32767 is NOT prime. ❌
2^16 - 1 = 65535 is NOT prime. ❌
2^17 - 1 = 131071 is PRIME. ✅
2^18 - 1 = 262143 is NOT prime. ❌
2^19 - 1 = 524287 is PRIME. ✅
2^20 - 1 = 1048575 is NOT prime. ❌
2^21 - 1 = 2097151 is NOT prime. ❌
2^22 - 1 = 4194303 is NOT prime. ❌
2^23 - 1 = 8388607 is NOT prime. ❌
2^24 - 1 = 16777215 is NOT prime. ❌
2^25 - 1 = 33554431 is NOT prime. ❌
2^26 - 1 = 67108863 is NOT prime. ❌
2^27 - 1 = 134217727 is NOT prime. ❌
2^28 - 1 = 268435455 is NOT prime. ❌
2^29 - 1 = 536870911 is NOT prime. ❌
2^30 - 1 = 1073741823 is NOT prime. ❌
2^31 - 1 = 2147483647 is PRIME. ✅
2^32 - 1 = 4294967295 is NOT prime. ❌
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
'''
