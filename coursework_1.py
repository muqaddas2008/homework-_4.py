# ism = "Muqaddas"
# yosh = "18"

# print("Salom", ism, end = "!")
# print("Siz", yosh, "yoshdasiz")



# a = float(input("Radiusni kiriting:"))
# r = 3.14 * a ** 2
# print("Yuza = ", r)


# a = int(input("Sekundlar sonini kiriting: "))

# soat = a // 3600
# daqiqa = (a % 3600) // 60
# sekund = a % 60

# print("Soat:", soat)
# print("Daqiqa:", daqiqa)
# print("Sekund:", sekund)


# mahsulot1 = input("1-mahsulotni kiriting: ")
# narx1 = int(input("Narxini kiriting: "))
# soni1 = int(input("Sonini kiriting: "))

# mahsulot2 = input("2-mahsulotni kiriting: ")
# narx2 = int(input("Narxini kiriting: "))
# soni2 = int(input("Sonini kiriting: "))

# pul = float(input("Berilgan pul: "))

# jami = narx1 * soni1 + narx2 * soni2
# chegirma = jami * 0.10
# tolov = jami - chegirma
# qaytim = pul - tolov

# print("---CHEK---")

# print("Jami narx:", jami)
# print("Chegirma:", chegirma)
# print("To'lov:", tolov)
# print("Qaytim:", qaytim)

# print("Market nomi: Korzinka", "Sana: 12/4/2026")
# print("Xaridingiz uchun rahmat!")


# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))

# if a > b:
#     print("Eng katta son: ", a )
# else:
#     print("Eng katta son: ", b)    

# son = int(input("Sonni kiriting: "))

# if son > 0:
#     print("Musbat son")
# elif son < 0:
#     print("Manfiy son")
# else:
#     print("Son nolga teng!")    

# a = int(input("Uchburchakning birinchi tomonini kiriting: "))
# b = int(input("2-tomonini kiriting: "))
# c = int(input("3-tomonini kiriting: "))

# if a < b +c:
#     print("Bunday uchburchak mavjud!")
# else:
#     print("Bunday uchburchak mavjud emas!")    


# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# c = input("Bitta amal kiriting (* , + , -, /): ")

# if c == "*":
#     print(f"{a} * {b} = {a*b}")
# elif c == "+":
#     print(f"{a} + {b} = {a+b}")
# elif c == "-":
#     print(f"{a} - {b} = {a-b}")
# elif c == "/":
#     if b != 0:
#         print(f"{a} / {b} = {a/b}")
#     else:
#         print("Nolga bo'lish mumkin emas")

# soni = 10

# while soni >= 1:
#     print(soni)
#     soni -= 1

# print("START!")




# son = 1
# yigindi = 0

# n = int(input("n ni kiriting: "))

# while son <= n:

#     if son % 2 == 0:
#         yigindi += son

#     son += 1

# print("Juft sonlar yigindisi:", yigindi)

# son = 1

# faktorial = 1

# n = int(input("n ni kiriting: "))

# while son <= n:
#     faktorial *= son
#     son +=1

# print("Faktorial: ", faktorial)  

n = int(input("n= "))

i = 1
fakt = 1
while i<=n:
    fakt *= i
    i+=1
print(fakt)    
