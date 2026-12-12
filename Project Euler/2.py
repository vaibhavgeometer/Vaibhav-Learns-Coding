def sum_of_even_fibo_nums():
    a, b = [1,2], 0
    while a[-1] < 4*(10**6):
        a.append(a[-1]+a[-2])
    for i in a:
        if i%2 == 0:
            b += i
    return b

print(sum_of_even_fibo_nums())

'''
Output:
4613732
'''