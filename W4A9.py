n = int(input())
i = 1
while i * i <= n:
    so_chinh_phuong = i * i
    chuoi = str(so_chinh_phuong)
    if len(set(chuoi)) == len(chuoi):
        print(so_chinh_phuong, end=" ")
    i += 1