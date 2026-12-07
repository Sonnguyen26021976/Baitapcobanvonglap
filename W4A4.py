n = int(input())
if n == 0:
    print(1)
else:
    n = abs(n)
    dem = 0
    while n > 0:
        dem += 1
        n //= 10
    print(dem)