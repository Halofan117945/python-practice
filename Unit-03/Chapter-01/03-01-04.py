print("Hint: Type 'banana' at any time to escape the madness.")
answer = input("What are you doing? ")

while answer != "banana":
  answer = input(f"Why '{answer}'? ")

print("Fine, you win. Goodbye!")