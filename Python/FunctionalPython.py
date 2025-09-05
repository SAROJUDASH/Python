# double = lambda x: x * 2
# print(double(4))  # Output: 8

# greater = lambda x, y: x > y
# print(greater(5, 3))  # Output: True

# MAP function: 
# numbers = [1, 2, 3, 4]
# squares = list(map(lambda x: x ** 2, numbers))
# print(squares)  # [1, 4, 9, 16]

# filter
# Filters the elements according to our condition
# numbers =[1, 2, 3, 4, 5] 
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# print(even_numbers)  # [2, 4]

# from functools import reduce
# numbers = [1, 2, 3, 4, 5, 6]
# sum_all = reduce(lambda x, y: x + y, numbers)
# print(sum_all)  # 21

names = ['John', 'Mary', 'Sam']
scores = [90, 85, 80]
combined = list(zip(names, scores))
print(combined)  # [('John', 90), ('Mary', 85), ('Sam', 80)]