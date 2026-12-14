N = int(input())

if N > 0:
    for i in range(N):
        print("meow")
elif N == 0:
    pass  # Does nothing, matching the requirement to print 0 times
else:
    print("Invalid input")