numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for i in numbers:
    num1 = i * 1
    num2 = i * 2
    num3 = i * 3
    num4 = i * 4
    num5 = i * 5
    num6 = i * 6
    num7 = i * 7
    num8 = i * 8
    num9 = i * 9
    print(f"{num1} {num2} {num3} {num4} {num5} {num6} {num7} {num8} {num9}")

# 別解
for i in range(1, 10):
    for j in range(1, 10):
        result = i * j
        print(f"{result} ", end="")

    print("\n", end="")
