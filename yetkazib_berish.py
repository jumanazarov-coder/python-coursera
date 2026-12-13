summa = int(input("Summa kiriting:"))
km = float(input("Km kiriting: "))
if summa <= 0 or km <= 0:
    print("Xato! Summa va masofa 0 dan katta bolishi kerka.")
elif summa >= 200000:
    print("Yetkazib berish BEPUL! jami to'lov: ", summa )
elif km <= 5:
    print("Yetkazib berish narxi 10000 som", summa + 10000)
elif km <= 15:
    print("Yetkazib berish narxi 20000 som", summa + 20000)
else:
    print("Kechirasiz, 15 km dan uzoqqa yetkazib berish mavjud emas."  )


