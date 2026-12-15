# while True:
#     line = input('kiritish: ')
#     if line[0] == '#':
#         continue  # '#' bilan boshlansa chop etmaydi, boshiga qaytadi
#     if line == 'done':
#         break
#     print(line)


# while True:
#     parol = input('Parol kiriting: ')

#     if parol == '12345':
#         print('Xush kelibsiz!')
#         break
#     print('Noto\'g\'ri parol, qayta urinib ko\'ring.')


while True:
    xabar = input('Xabar kiriting: ')

    if xabar == "":
        continue  # bo'sh xabar kiritilsa, boshiga qaytadi
    if xabar == 'stop':
        break
    print('siz yozdingiz: ' + xabar)
