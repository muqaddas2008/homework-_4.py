n = int(input("Son: "))
tub = True

if n < 2:
    tub = False

for i in range(2, n):
    if n % i == 0:
        tub = False
        break

if tub:
    print(f"{n} - tub son")   
else:
    print(f"{n} - tub son emas!")     

  