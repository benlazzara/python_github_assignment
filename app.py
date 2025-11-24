# Welcome message
print("Welcome to my Python program!")
# Ask the user for input
hours_input = input("How many hours did you study today? ")
# Convert input safely
try:
    hours = float(hours_input)
except ValueError:
    print("Please enter a valid number.")
    exit()
# Perform calculation
weekly_hours = hours * 7
# Display result
print(f"You will study about {weekly_hours} hours this week.")