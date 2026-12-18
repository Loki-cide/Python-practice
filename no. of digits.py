num = int(input("Enter a digit: "))

original = num
count = 0

while (num>0):
    num = num // 10
    count = count + 1

print(f"The number of digits in {original} is:", count)