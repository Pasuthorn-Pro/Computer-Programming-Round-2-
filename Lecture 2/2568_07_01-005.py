def comma(num, decimal=2):
    return f"{num:,.{decimal}f}"

# Get user data
name = input("What is your name: ")
age = int(input("Enter your age: "))
income = float(input("What is your income? "))

# Display the data
print("Here is your data.")
print("Name:", name)
print("Age:", age)
print("Income:", comma(income))
