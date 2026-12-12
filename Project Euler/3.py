def list_of_primes(x):
    primes = [2,3]
    for j in range(4, x + 1):
        truth = True
        for i in primes:
            if j % i == 0:
                truth = False
        if truth == True:
            primes.append(j)
    return primes

def list_of_primes_reversed(y):
    u = list_of_primes(y)
    v = u[::-1]
    return v

def largest_prime_factor(number):
    primes = list_of_primes_reversed(number)
    answer = 0
    for k in primes:
        if number%k == 0:
            answer = k
            break
    return answer

print(largest_prime_factor(600851475143))

'''
Output:

'''



