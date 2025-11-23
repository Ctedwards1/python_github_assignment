print("Welcome to the Python GitHub Assignment App!")
hours = input("How many hours did you actually study today? ")
hours = float(hours)
weekly_hours = hours * 7
print(f"You studied {weekly_hours} hours this week! Good Job!")
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()
    # The End Code runs smoothly