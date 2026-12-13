# def qaytim_hisobla(berilgan_pul, narx):
#     if berilgan_pul < narx:
#         print("Yetarli mablag' mavjud emas.", narx - berilgan_pul, "so'm yetishmayapti.")
#     else:
#         qaytim = berilgan_pul - narx
#         print("Xaridingiz uchun rahmat!  Qaytim:", qaytim, "so'm")

# qaytim_hisobla(50000, 32000)
# qaytim_hisobla(10000, 150000)
# qaytim_hisobla(100000, 100000)




def svet_hisobla(kvt):
    if kvt <= 200:
        summa = kvt * 450
    else:
        summa = (200* 450) + (kvt - 200) * 900
    print("Sizning to'lashingiz kerak bo'lgan summa:", summa, "so'm")

sarflangan = float(input("Necha kvt elektr ishlatdingiz? "))

svet_hisobla(sarflangan)
