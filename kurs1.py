matn = input("Son kiriting: ")
try:
    son = int(matn)      # Faqat shu qator xavfli!
except:
    son = -1             # Xato bo'lsa, dastur portlamaydi, son = -1 bo'ladi

if son > 0:
    print("Ajoyib ish!")
else:
    print("Bu son emas!")
