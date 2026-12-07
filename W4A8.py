n = int(input())
buoc = 0
while True:
    tam = n
    rev = 0
    while tam > 0:
        rev = rev * 10 + tam % 10
        tam //= 10
    if n == rev:
        break
    n = n + rev
    buoc += 1

print(buoc, n)