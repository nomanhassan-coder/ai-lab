year = int(input("Year: "))
is_leap_year = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
print(f"{year} is {'a leap year' if is_leap_year else 'not a leap year'}.")
