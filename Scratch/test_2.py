a = [1,2]
b = 0
while a[-1] < 4*(10**6):
    a.append(a[-1]+a[-2])

for i in a:
    print(i)

print(a)


