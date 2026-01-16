rows, cols = list(map(int, input().split()))

field = [list(map(int, input().split())) for _ in range(rows)]
max_money = [[0] * cols for _ in range (rows)]
max_money[0][0] = field[0][0]

for i in range(1, rows):
    max_money[i][0] = max_money[i - 1][0] + field[i][0]
for j in range(1, cols):
    max_money[0][j] = max_money[0][j - 1] + field[0][j]

for i in range(1, rows):
    for j in range(1, cols):
        max_money[i][j] = max(max_money[i-1][j], max_money[i][j-1]) + field[i][j]

print(max_money[-1][-1])