1
d = int(input("Oy kirit: "))

if d == 12 or d == 1 or d == 2: 
    print(f"{d} oy bu Qish")
elif d == 3 or d == 4 or d == 5:
    print(f"{d} oy buBahor")
elif d == 6 or d == 7 or d == 8:
    print(f"{d} oy bu Yoz")
elif d == 9 or d == 10 or d == 11:
    print(f"{d} oy bu Kuz")
else:
    print("Bunday fasl yo'q")
# 2
i = int(input("Hafta kuni kirit: "))

if i == 1:
    print(f"{i} bu Dushanba")
elif i == 2:
    print(f"{i} bu Seshanba")
elif i == 3:
    print(f"{i} bu Chorshanba")
elif i == 4:
    print(f"{i} bu Payshanba")
elif i == 5:
    print(f"{i} bu Juma")
elif i == 6:
    print(f"{i} bu Shanba")
elif i == 7:
    print(f"{i} bu Yaksanba")
else:
    print("Bunday hafta kini yo'q")
