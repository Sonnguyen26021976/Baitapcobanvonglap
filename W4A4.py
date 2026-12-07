n = int(input())
if n < 0 :
    n = n * -1
    dem = 0
    while n > 0:
        dem = dem + 1
        n = n // 10
    print(dem)
elif n == 0 :
    print(1)
else :
    dem = 0
    while n > 0 :
        dem = dem + 1
        n = n // 10
    print(dem)