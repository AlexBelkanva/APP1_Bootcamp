def calculate_derivative(coeffs, x):
    derivative_value = 0
    degree = len(coeffs) - 1
    
    for i in range(degree):
        derivative_value += coeffs[i] * (degree - i) * (x ** (degree - i - 1))
    
    return derivative_value


degree, x = map(float, input().split())
degree = int(degree)
coeffs = []
print()
for _ in range(degree + 1):
    coeff = float(input())
    coeffs.append(coeff)

result = calculate_derivative(coeffs, x)

print(f"{result:.3f}")