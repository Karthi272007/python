a = 0
b = 1

while a < 50:
    print(a, end=" ")
    temp = a + b
    a = b
    b = temp
