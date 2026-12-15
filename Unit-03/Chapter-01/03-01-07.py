p = int(input())
is_prime = True
divisor = 2

while divisor * divisor <= p:
  if p % divisor == 0:
    is_prime = False
    break
  divisor += 1

print(is_prime)