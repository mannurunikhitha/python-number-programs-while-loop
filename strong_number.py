n = int(input("Enter a number: "))
temp = n
sum1 = 0

while temp > 0:
    digit = temp % 10

    fact = 1
    i = 1
    while i <= digit:
        fact *= i
        i += 1

    sum1 += fact
    temp //= 10

if sum1 == n:
    print("Strong Number")
else:
    print("Not a Strong Number")
