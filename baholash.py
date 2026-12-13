ball = int(input("Iltimos, ballingizni kiriting: "))

if ball < 0 or ball > 100:
    print("Xato! Ball 0 dan 100 gacha bo'lishi kerak.")
elif ball >= 86:
    print("Alo baholash tizimi: Sizning ballingiz:", ball)
elif ball >= 71:
    print("Yaxshi baho! Sizning natijangiz: 5")
elif ball >= 56:
    print("O'rtacha baho! Sizning natijangiz: 4")
else:
    print("Sizning ballingiz:", ball, "- Sizning baho: 3")
