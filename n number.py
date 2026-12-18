num = int(input("Enter a number: "))

if num < 0:
    print("The number is negative")

else:
    sum = 0
    i = 0
    while (i <= num):
        sum += i
        i += 1
    print(f"The sum of {num} natural numbers is: ",sum)