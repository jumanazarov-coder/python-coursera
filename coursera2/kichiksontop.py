# smallest = None
# for value in [9, 41, 12, 3, 74, 15]:
#     if smallest is None:
#         smallest = value
#     elif value < smallest:
#         smallest = value

# print('Eng kichik son:', smallest)  # Natija: 3


# is va is not — oddiy == dan kuchliroq tekshiruv operatorlari. Python’da ularni faqat None, True va False bilan ishlatish tavsiya etiladi (oddiy sonlar uchun == ishlatiladi).



# eng_arzon = None  # Hali birorta narx ko'rmadik (bo'sh)
# narxlar = [45000, 32000, 50000, 18000, 27000]

# for narx in narxlar:
#     if eng_arzon is None:
#         eng_arzon = narx        # 1-aylanish: 45000 avtomatik eng arzon bo'ladi
#     elif narx < eng_arzon:
#         eng_arzon = narx        # Keyingi narx 45000 dan kichik bo'lsa, yangilanadi

# print("Eng arzon narx:", eng_arzon)  # Natija: 18000



eng_kichik = None

while True:
    qiymat = input("Son kiriting (to'xtatish uchun 'done'): ")
    if qiymat == "done":
        break

    son = int(qiymat)
    if eng_kichik is None or son < eng_kichik:
        eng_kichik = son

print("Kiritilgan eng kichik son:", eng_kichik)
