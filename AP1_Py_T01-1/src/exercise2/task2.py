original_num = int(input())
num = original_num
reversed_num = (num % 10)
while num // 10 > 0 and original_num > 0:
    num //= 10
    reversed_num = reversed_num * 10 + (num % 10)
    
is_palindrome = (reversed_num == original_num)
print('True' if is_palindrome else 'False')
