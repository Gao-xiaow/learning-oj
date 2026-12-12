import sys
n = []

def sum1(x):
    if x == 1 or x == 3 or x == 5 or x == 7 or x == 8 or x == 10 or x == 12:
        print(31)
    elif x == 2:
        print(29)
    else:
        print(30)

def sum2(x):
    if x == 1 or x == 3 or x == 5 or x == 7 or x == 8 or x == 10 or x == 12:
        print(31)
    elif x == 2:
        print(28)
    else:
        print(30)

for line in sys.stdin:
    n = line.strip()
    a = n[0:5]
    b = n[5:7:1]
    a = int(a)
    b = int(b)
    if a % 4 == 0 and a % 100 == 0 and a % 400 != 0:
        sum2(b)
    elif a % 4 == 0:
        sum1(b)
    else:
        sum2(b)