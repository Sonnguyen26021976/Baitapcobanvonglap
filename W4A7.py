n = int(input())
maxsnt = 0
for i in range(1,n + 1) :
    if n % i == 0 :
        dem = 0
        for j in range(1,i+1) :
            if i % j == 0 :
                dem = dem + 1
        if dem == 2 :
            maxsnt = i
print(maxsnt)