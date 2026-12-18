minimum = int(input())

days = minimum // 1440
hours = (minimum % 1440) // 60
minutes = minimum % 60

print(f"{days} діб {hours} год {minutes} хв ")