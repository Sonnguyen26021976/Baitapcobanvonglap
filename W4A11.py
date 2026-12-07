n = int(input())
so_luong_uoc = 0
for i in range(1,n+1) :
    if i % 2 == 0 and n % i == 0 :
        so_luong_uoc += 1
print(so_luong_uoc)
