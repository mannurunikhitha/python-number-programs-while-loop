n = int(input("Enter a number: "))
temp = n
sum1 = 0

while temp > 0:
    sum1 += temp % 10
    temp //= 10

if n % sum1 == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")
