rows = 5
k = 0 
for i in range(1, rows+1):
    for space in range(1, (rows-i)+1):
        print(end="  ")
    while k!=(2*i-1):
        print("* ", end="")
        k += 1
    k = 0
    print()
rows2 = 6
for i in range(rows2, 1, -1):
    for space in range(0, rows2-i):
        print("  ", end="")
    for j in range(i, 2*i-1):
        print("* ", end="")
    for j in range(1, i-1):
        print("* ", end="")
    print()
tem=5
t=5
for x in range(1,t):
    num=tem
    if(x==1):
        for i in range(1,num):
            print("   ","  "*i,"*  *")
        for j in range(1,num):
            num=num-1
            print("   ","  "*num,"* *")
    elif(x==2):
        for i in range(1,num):
            print("   ","  "*i,"**")
        for j in range(1,num):
            num=num-1
            print("   ","  "*num,"**")
    