mydict = {
    '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
    '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '.': '.', '-': '-'
}


def is_valid_number(num):
    if not num:
        return False
    allowed_chars = set(mydict.keys())
    if not all(char in allowed_chars for char in num):
        return False

    if num.count('-') > 1:
        return False
    if '-' in num and num.index('-') != 0:
        return False

    if num.count('.') > 1:
        return False

    return True


num = input()
if not is_valid_number(num):
    print('Error')

else:
    result = 0
    negative = False
    decimal_places = 0

    # Обработка знака
    if num[0] == '-':
        negative = True
        num = num[1:]
    for char in num:
        if char == '.':
            break
        result = result * 10 + mydict[char]

    # Обработка дробной части
    if '.' in num:
        decimal_part = num.split('.')[1]
        for char in decimal_part:
            result = result * 10 + mydict[char]
            decimal_places += 1

    if decimal_places > 0:
        result /= 10**decimal_places

    if negative:
        result = -result

    # Вывод результата
    print(result * 2)
