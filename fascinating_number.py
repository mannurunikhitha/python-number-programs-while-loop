n = int(input("Enter a number: "))

s = str(n) + str(n * 2) + str(n * 3)

if len(s) == 9 and ''.join(sorted(s)) == '123456789':
    print("Fascinating Number")
else:
    print("Not a Fascinating Number")
