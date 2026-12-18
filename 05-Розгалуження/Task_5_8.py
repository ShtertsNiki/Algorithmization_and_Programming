import math

a, b, c = map(float, input().split())

if a == 0:
    if b == 0:
        if c == 0:
            print("infinite solutions")
        else:
            print("no roots")
    else:
        x = -c / b
        print(f"linear: x={x:g}")
else:
    d = b**2 - 4 * a * c
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"x1={x1:g}, x2={x2:g}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"x={x:g}")
    else:
        print("no roots")