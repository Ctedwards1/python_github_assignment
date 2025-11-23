print("Welcome to the Python GitHub Assignment App!")
hours = input("How many hours did you study today? ")
hours = float(hours)
weekly_hours = hours * 7
print(f"You studied {weekly hours} hours so ffar this week! Good Job!")
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()