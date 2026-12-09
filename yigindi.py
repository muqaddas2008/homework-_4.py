yigindi = 0
soni = 0

while True:
    son = int(input("Son (0 - chiqish): "))


    if son == 0:
        break
    else:
        yigindi += son
        soni += 1   

print(f"Yigindi: {yigindi}")
print(f"Kiritilgan sonlar soni: {soni}")     


