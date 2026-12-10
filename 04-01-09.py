n = int(input())

numbers = []


for _ in range(n):
    num = int(input())
    numbers.append(num)

print(f"unsorted list: {numbers}")

print(f"sorted list: {sorted(numbers)}")