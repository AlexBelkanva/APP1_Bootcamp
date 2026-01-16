num = input()
if num.isdigit():
    num = int(num)
    Pascal_triangle = []
    
    for i in range(num):
        row = [1] * (i + 1)
        for j in range(i + 1):
            if j != 0 and j != i:
                row[j] = Pascal_triangle[i-1][j-1] + Pascal_triangle[i-1][j]
        Pascal_triangle.append(row)
    for r in Pascal_triangle:
        print(*r)
else:
    print("Natural number was expected")
