xue = 2025
for i in range(1,300):
    if xue > 0:
        if (i % 2 == 0) and (i % 3 == 0):
            xue -= 14
            continue
        if (i % 2 == 0) and (i % 3 == 1):
            xue -= 9
            continue
        if (i % 2 == 0) and (i % 3 == 2):
            xue -= 17
            continue
        if (i % 2 != 0) and (i % 3 == 0):
            xue -= 27
            continue
        if (i % 2 != 0) and (i % 3 == 1):
            xue -= 22
            continue
        if (i % 2 != 0) and (i % 3 == 2):
            xue -= 30
            continue
        else:
            continue
    else:
        print(i-1)
        break