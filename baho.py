ball = int(input("Ball (0-100) : "))

if ball >= 90:
    baho = 5
elif ball >= 70:
    baho = 4
elif ball >= 50:
    baho = 3
elif 0 <= ball < 50:
    baho = 2
else:   
    print("Notogri ball!")

print(f"Baho: {baho}")             
