def comma(num, decimal=2):
    return f"{num:,.{decimal}f}"

hour_worked = int(input("Enter your hour worked: "))
pay_rate = int(input("Enter work rate: "))

if hour_worked > 40:
    overtime_hours = hour_worked - 40
    gross_pay = (40 * pay_rate) + (overtime_hours * pay_rate * 1.5)
else:
    gross_pay = hour_worked * pay_rate

print("The gross pay is:", comma(gross_pay))