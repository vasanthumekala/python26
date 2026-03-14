n = int(input())

k = 0
for i in range(1,n+1):
    dots = ". " * (n-i)
    zero = "0 " * (i + k)
    k += 1
    print(dots+zero+dots)

for i in range(1,n):
    s = n - i
    dots = ". " * (i)
    zero = "0 " *  ((2*s)-1)
    print(dots+zero+dots)

# This code takes an integer input 'n' and prints a pattern of dots and zeros. The pattern consists of two parts: the upper part which forms a pyramid shape with zeros, and the lower part which forms an inverted pyramid shape with zeros. The number of zeros increases in the upper part and decreases in the lower part, while the number of dots adjusts accordingly to maintain the shape.