# Check whether a number is even or odd

def is_even(a):
    if a%2 == 0:
        return True
    elif a%2 == 1:
        return False

print(is_even(292))
print(is_even(7433))
print(is_even(297))
print(is_even(743))

'''
Output:
True
False
False
False
'''