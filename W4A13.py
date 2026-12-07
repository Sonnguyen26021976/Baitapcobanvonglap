def tong_uoc(n):
    s = 0
    for i in range(1,n):
        if n % i == 0:
            s = s + i
    return s
a,b = map(int,input().split())
if a == b :
    print("Yeu cau nhap 2 so khac nhau de thoa man dieu kien so than thiet!")
else :
    if tong_uoc(a) == b and tong_uoc(b) == a:
        print("true")
    else :
        print("false")
