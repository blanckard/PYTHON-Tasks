number = int(input("Enter a five digit integer: "))
a = number // 10000
b = (number // 1000) % 10
c = (number // 100) % 10
d = (number // 10) % 10
e = number % 10
result = a, '   ', b, '   ', c, '   ', d, '   ', e
print(result)
