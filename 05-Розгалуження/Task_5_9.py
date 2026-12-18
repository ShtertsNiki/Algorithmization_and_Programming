weight_str, ticket_class = input().split()
weight = float(weight_str)

if ticket_class == "econom":
    limit = 20
else:
    limit = 30

if weight > limit:
    surcharge = (weight - limit) * 15
else:
    surcharge = 0

print(f"{surcharge:g}")