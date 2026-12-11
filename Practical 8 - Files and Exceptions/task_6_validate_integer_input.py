while True:
    try:
        number = int(input("Enter a whole number: "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        continue
    print(f"Valid whole number: {number}")
    break
