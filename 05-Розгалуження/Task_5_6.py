score = int(input())

if 90 <= score <= 100:
    print("A")
elif 82 <= score <= 89:
    print("B")
elif 74 <= score <= 81:
    print("C")
elif 64 <= score <= 73:
    print("D")
elif 60 <= score <= 63:
    print("E")
elif 35 <= score <= 59:
    print("FX")
elif 0 <= score <= 34:
    print("F")
else:
    print("Invalid score")