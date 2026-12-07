import math
a,b = map(int,input().split())
so_tien = a
for i in range(1,b+1) :
    so_tien = so_tien * (1 + 0.7/100)
print(math.floor(so_tien))
