parol = input()
urinishlar = 0
while True:
    kiritilgan = input()
    urinishlar += 1
    if kiritilgan == parol:
        print("Ochildi")
        break
    print("Xato")
print("Urinishlar:", urinishlar)