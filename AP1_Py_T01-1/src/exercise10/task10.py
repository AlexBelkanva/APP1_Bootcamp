n, required_time = map(int, input().split())

if n <= 0 or required_time <= 0:
    print("Error")
else:
    appliances = []

    for _ in range(n):
        year, cost, work_time = map(int, input().split())
        if year <= 0 or cost <= 0 or work_time <= 0:
            print("Error")
            break
        appliances.append((year, cost, work_time))
    else:  
        min_cost = float('inf')
        result_year = None

        for i in range(n):
            for j in range(i + 1, n):
                if (appliances[i][0] == appliances[j][0] and 
                    appliances[i][2] + appliances[j][2] == required_time):
                    total_cost = appliances[i][1] + appliances[j][1]
                    if total_cost < min_cost:
                        min_cost = total_cost
                        result_year = appliances[i][0]

        if min_cost < float('inf'):
            print(min_cost)
        else:
            print("Error")