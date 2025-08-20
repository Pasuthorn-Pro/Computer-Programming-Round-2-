def calc_sum_aver():
    num_user = []
    for i in range(0,5):
        user = float(input(f"Enter number {i+1}: "))
        num_user.append(user)
        sum_user = sum(num_user)
        avg = sum_user / len(num_user)


    print(f"Sum: {sum_user:.2f}")
    print(f"Average: {avg:.2f}")

        

(calc_sum_aver())