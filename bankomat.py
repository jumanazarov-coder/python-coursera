# togri_pin = "1234"
# kiritilgan_pin = input("PIN-kodni kiriting: ")

# if kiritilgan_pin == togri_pin:
#     print("Xush kelibsiz! PIN-kod to'g'ri.")
# else:
#     print("Xato! PIN-kod noto'g'ri.")



balans = 100000  # Misol uchun
togri_pin = "1234"
kiritilgan_pin = input("Iltimos, PIN kodni kiriting: ")

if kiritilgan_pin == togri_pin:
    print("Pin kod togri! Balansingiz:", balans, "so'm")

    summa = int(input("qancha pul yechmoqchisiz? "))
    if summa <= 0:
        print("Noto'g'ri summa kiritildi!")
    elif summa <= balans:
        balans = balans - summa
        print("marhamat, pul yechildi", summa, "som")
        print("qolgan balans:", balans, "so'm")
    else:
        print("Hisob mablag'i yetarli emas!")
else:
    print("Pin kod noto'g'ri! Iltimos, qayta urinib ko'ring.")
