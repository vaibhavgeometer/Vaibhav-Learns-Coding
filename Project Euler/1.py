# https://projecteuler.net/problem=1

def sum_of_multiples_of_3_and_5_below_1000():
    i, a = 1, 0
    while i < 1000:
        if i%3 == 0 or i%5 == 0:
            a += i
        i += 1
    return a

print(sum_of_multiples_of_3_and_5_below_1000())

'''
Output:
233168
'''