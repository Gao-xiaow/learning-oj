import sys
for line in sys.stdin:
    n,m = line.strip().split(".")
    n = int(n)
    m = int(m)
    d = m
    c =  n % 10
    b =  ( n % 100 ) // 10
    a = n // 100
    print(a * 0.001 + b * 0.01 + c * 0.1 + d )