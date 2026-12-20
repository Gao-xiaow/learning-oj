import sys
for line in sys.stdin:
    a,b,c = map(float,line.strip().split())
    p = ( a + b + c ) * 0.5
    A = p - a
    B = p - b
    C = p - c
    num = p * A * B * C
    num1 = num ** 0.5
    num2 = f"{num1:.1f}"
    print(num2)