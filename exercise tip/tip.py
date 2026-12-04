 def main():
    try:
        dollars = dollars_to_float(input("How much was the meal? "))
        percent = percent_to_float(input("What percentage would you like to tip? "))
        tip = dollars * percent
        print(f"Leave ${tip:.2f}")
    except ValueError:
        print("Please enter a valid number.")


def dollars_to_float(d):
    # Remove "$" from d and return it as a float


def percent_to_float(p):
    # Remove "%" from p, convert to float, and divide by 100


main()
