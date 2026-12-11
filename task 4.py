#1) expected output is 122333444455555
a = 1

while a <= 5:
    b = 1
    while b <= a:
        print(a, end="")
        b = b + 1
    a = a + 1
  #2) expected output is 12213332214444333221555554444333221
  a = 1

while a <= 5:
    b = a
    while b >= 1:
        print(str(b) * b, end="")
        b = b - 1
    a = a + 1
