n = int(input("Enter a number: "))
temp = n
digits = len(str(n))
sum1 = 0

while temp > 0:
    digit = temp % 10
    sum1 += digit ** digits
    temp //= 10

if sum1 == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
    
