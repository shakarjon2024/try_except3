
# 1 - misol
royxat = [2, 6, 4, 7, 9, 3]
try:
    res = int(input('Indeks kiriting: '))
    print("Element: ", royxat[res])
except IndexError:
    print('Indeks chegaradan tashqarida')



# 2 - misol
try:
    son = int(input("1 dan 7 gacha son kiriting: "))
    res = son < 7
    print("Son 7 dan katta")
    value = int(input("Qayta son kiriting: "))
    print("Bu son togri")
except ValueError:
    print("Son xato")




# 3 - misol
try:
    son = int(input("Son kiriting: "))
    natija = 100 / son
    print(f"Natija: {natija}")
except ValueError:
    print("Iltimos, faqat son kiriting!")
except ZeroDivisionError:
    print("Nolga bo'lib bo'lmaydi!")
