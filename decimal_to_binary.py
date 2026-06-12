binary = int(input("Enter binary number: "))
decimal = 0
base = 1

while binary > 0:
    digit = binary % 10
    decimal += digit * base
    base *= 2
    binary //= 10

print("Decimal:", decimal)
