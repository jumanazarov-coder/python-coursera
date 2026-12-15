# total = 0.0
# count = 0
# max_expense = None
# min_expense = None
# while True:
#     raw_input = input("Harajatni kiriting (yoki 'done' deb yozing): ")
#     if raw_input == "done":
#         break
#     try:
#         amount = float(raw_input)
#     except:
#         print("Iltimos, raqam kiriting.")
#         continue
#     if amount <= 0:
#         print("Summa 0 dan katta bo'lishi kerak.")
#     total = total+ amount
#     count = count + 1
#     if max_expense is None or amount > max_expense:
#         max_expense = amount
#     if min_expense is None or amount < min_expense:
#         min_expense = amount
#     if count > 0:
#         print("Jami xarajatlar: ", count)
#         print("Umumiy summa: ", total)
#         print("O'rtacha xarajat: ",round (total/count,2))
#         print("Eng katta xarajat: ", max_expense)
#         print("Eng kichik xarajat: ", min_expense)
#     else:
#         print("Hech qanday xarajat kiritilmadi.")



# correct_pin = "1234"
# attempts = 0
# max_attempts = 3
# while attempts < max_attempts:
#     pin = input("Iltimos, PIN kodni kiriting: ")
#     attempts = attempts + 1
#     if pin == correct_pin:
#         print("Xush kelibsiz! Siz muvaffaqiyatli tizimga kirdingiz.")
#         break
#     else:
#         qoldi = max_attempts - attempts
#         if qoldi > 0:
#             print("Xato Pin! Qolgan urinishlar soni:", qoldi)
#         else:
#             print("Karta bloklandi. Iltimos, bank bilan bog'laning.")




def calculate_grade(score):
    if score >= 90:
        return 'A (Alo)'
    elif score >= 80:
        return 'B (Yaxshi)'
    elif score >= 70:
        return 'C (Qoniqarli)'
    elif score >= 60:
        return 'D (Qoniqarsiz)'
    else:
        return 'F (Yiqildi)'
score = [99,85,72,64,48]
for s in score:
    natija = calculate_grade(s)
    print(f"Ball: {s}, Baholash: {natija}")
