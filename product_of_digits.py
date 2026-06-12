n = int(input("Enter a number: "))
product = 1

while n > 0:
    product *= n % 10
    n //= 10

print("Product of Digits:", product)

