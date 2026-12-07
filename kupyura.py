summa = int(input("Summani kiriting: "))

a = summa // 50000
summa = summa % 10000

b = summa // 10000
summa = summa % 10000

c = summa // 1000

print("50000 somlik: ", a)
print("10000 somlik: ", b)
print("1000 somlik: ", c)