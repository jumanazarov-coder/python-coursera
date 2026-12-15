while True:
    line = input('> ')
    if line[0] == '#':
        continue  # '#' bilan boshlansa chop etmaydi, boshiga qaytadi
    if line == 'done':
        break
    print(line)
