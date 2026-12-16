n = int(input("Enter days: "))

for x in range(n, 0, -1):
    if x == 1:
        print("1 day until the holidays!")
    else:
        print(str(x) + " days until the holidays!")

print("Happy holidays!")