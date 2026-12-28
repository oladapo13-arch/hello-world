def ask_number(question, minimum, whole=False):
    """Keep asking until the user types a valid number."""
    while True:
        # Ignore spaces and any $ or % sign the user types
        answer = input(question).strip().strip("$%")
        try:
            number = int(answer) if whole else float(answer)
        except ValueError:
            print("Please type a number.")
            continue
        if minimum <= number < float("inf"):
            return number
        print(f"Please enter {minimum} or more.")


print("Welcome to PayUp!")
event = input("What was the event or occasion? ")
cost = ask_number("How much was it? ", 0)
service_charge = ask_number("Tip or service charge % (e.g. 20, or 0 for none): ", 0)
group_size = ask_number("How many people were in your group? ", 1, whole=True)

service_charge_total = cost * service_charge / 100
grand_total = cost + service_charge_total
total_per_person = grand_total / group_size

print("*" * 50)
print(f"Here's the breakdown for {event}:")
print("*" * 50)
print(f"Cost: ${cost:.2f}")
print(f"Service charges: ${service_charge_total:.2f}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total:.2f}")
print("*" * 50)
print(f"Each person must PayUp: ${total_per_person:.2f}")
