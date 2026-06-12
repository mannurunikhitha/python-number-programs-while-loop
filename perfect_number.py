n = int(input("Enter a number: "))
sum1 = 0
i = 1

while i < n:
    if n % i == 0:
        sum1 += i
    i += 1

if sum1 == n:
    print("Perfect Number")
else:
    print("Not a Perfect Number")
