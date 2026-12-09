yil = int(input("Yil: "))

if(yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print(f"{yil} - kabisa yili")
else:
    print(f"{yil} - kabisa yili emas!")    