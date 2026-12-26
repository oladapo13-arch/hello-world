print("Welcome to PayUp!")
event = input("What was the event or occasion? ")
cost = float(input("How much was it? "))
service_charge = int(input(
    "Was there a tip or a service charge? Enter a whole number (e.g. 20 for 20%): ").strip("$"))
group_size = int(input("How many people were in your group? "))
service_charge_total = cost * service_charge / 100
grand_total = cost + service_charge_total
total_per_person = grand_total / group_size

print("*" * 50)
print(f"Here's the breakdown for {event}:")
print("*" * 50)
print(f"Cost: ${cost:.2f}")
print(f"Service charges: ${service_charge_total:.2f}")
print(f"Group size: {group_size:.2f}")
print(f"Grand total: ${grand_total:.2f}")
print("*" * 50)
print(f"Each person must PayUp: ${total_per_person:.2f}")
