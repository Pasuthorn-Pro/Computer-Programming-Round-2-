def is_armstrong(number):
    number_str = str(number)
    num_digits = len(number_str)

    total = 0
    for digit in number_str:
        total += int(digit) ** num_digits

    if total == number:
        output_parts = []
        for digit in number_str:
            part = f"{int(digit)}^{num_digits}"
            output_parts.append(part)
        output = " + ".join(output_parts)
        
        print(f"{number} = {output}")
        return True
    else:
        print(f"{number} is not an Armstrong number")
        return False

print(is_armstrong(153))
print(is_armstrong(9474))
print(is_armstrong(123))