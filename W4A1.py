def tinh_tong(n):
    tong = 0
    if 0<= n <= 1000 :
        for i in range(1,n+1) :
            tong += i
        return tong
    else:
        return "Nhap lai so"
