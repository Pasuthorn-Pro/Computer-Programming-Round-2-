score = int(input("Enter a test score : "))
while True:
    if score < 0 or score > 100:
        print("ERROR: The score cannot be negative or greater than 100")
        score = int(input("Enter the correct score : "))
    else:
        print("The score is: ", score)