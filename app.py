print("Welcome to my Python program!")
hours_input = input("How many hours did you study today? ")

try:
    hours = float(hours_input)
except ValueError:
    print("Please enter a valid number.")
    exit()

weekly_hours = hours * 7

print(f"You will study about {weekly_hours} hours this week.")