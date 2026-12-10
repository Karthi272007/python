#if-elif-else
marks = int(input("Enter marks (0-100): "))

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")
# nested
age = int(input("Enter your age: "))
monthly_income = int(input("Enter monthly income: "))

if age >= 25:
    if monthly_income >= 25000:
        print("Eligible for loan")
    else:
        print("Not eligible: income is below the minimum requirement")
else:
    print("Not eligible: age must be at least 25")
  #match case
  choice = input("Enter command (start, stop, status): ").strip().lower()

match choice:
    case "start":
        print("System starting...")
    case "stop":
        print("System stopping...")
    case "status":
        print("System is running normally.")
    case _:
        print("Invalid command")
