import math

lst = []

while True:
    user_input = input()
    if user_input == '':
        break
    lst.append(list(map(int, user_input.split())))

result = 0
square = 0
circle = 0


def check_lst(lst, i, j):
    if i < 0 or j < 0 or j == len(lst[0]) or i == len(lst):
        return 0

    elif lst[i][j] == 0:
        return 0

    lst[i][j] = 0
    res = 1
    res += check_lst(lst, i, j + 1)  # ВПРАВО
    res += check_lst(lst, i, j - 1)  # ВЛЕВО
    res += check_lst(lst, i - 1, j)  # ВВЕРХ
    res += check_lst(lst, i + 1, j)  # ВНИЗ
    return res

def what_figure(area):
    if int(math.sqrt(area)) ** 2 == area:
        return 1
    else:
        return 2

for i in range(len(lst)):
    for j in range(len(lst[0])):
        if lst[i][j] == 1:
            result = check_lst(lst, i, j)
            if what_figure(result) == 1:
                square += 1
            elif what_figure(result) == 2:
                circle += 1

print(square, circle)
