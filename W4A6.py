a,b = map(int,input().split())
tong = 0
for i in range(a,b+1):
    dem = 0
    for j in range(1,i+1) :
        if i % j == 0 :
            dem += 1
    if dem == 2 :
        tong += i
print(tong)